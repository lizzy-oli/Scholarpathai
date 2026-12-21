"""
ScholarPath AI — Flask Web Application
A modern, responsive scholarship discovery, eligibility analysis, and application
tracking system for students.
"""

import os
import sys
import socket
import secrets
import threading
import webbrowser
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify

import database as db
from scholarships_data import SAMPLE_SCHOLARSHIPS, SCHOLARSHIPS_BY_ID, OFFICIAL_PORTALS
from eligibility_engine import evaluate_eligibility, rank_scholarships_for_profile

app = Flask(__name__)
# In production, use SECRET_KEY environment variable. If not set, generate a secure random key.
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

# Initialize SQLite database schema
db.init_db()


# ---------------------------------------------------------------------------
# Template Context Processors
# ---------------------------------------------------------------------------
@app.context_processor
def inject_global_data():
    """Injects saved application count and current profile into all templates."""
    try:
        profile = db.get_profile()
        saved_ids = db.get_saved_scholarship_ids()
        tracker_stats = db.get_tracker_stats()
    except Exception:
        profile = {}
        saved_ids = set()
        tracker_stats = {"total": 0}

    return {
        "current_profile": profile,
        "saved_scholarship_ids": saved_ids,
        "tracker_stats": tracker_stats,
        "total_catalog_count": len(SAMPLE_SCHOLARSHIPS)
    }


# ---------------------------------------------------------------------------
# Core Routes
# ---------------------------------------------------------------------------
@app.route("/")
@app.route("/dashboard")
def dashboard():
    """Main dashboard displaying stats, recommendations, and recent activity."""
    profile = db.get_profile()
    saved_ids = db.get_saved_scholarship_ids()
    tracker_stats = db.get_tracker_stats()
    tracked_apps = db.get_tracked_applications()

    # Rank all scholarships against student profile
    ranked = rank_scholarships_for_profile(profile, SAMPLE_SCHOLARSHIPS)

    # Filter statistics
    fully_eligible_count = sum(1 for r in ranked if r["is_eligible"])
    potential_count = sum(1 for r in ranked if not r["is_eligible"] and r["match_score"] >= 60)

    # Top recommendations (top 4 best matches)
    recommendations = ranked[:4]

    # Upcoming deadlines within catalog (sorted by deadline date)
    upcoming_deadlines = sorted(SAMPLE_SCHOLARSHIPS, key=lambda s: s.get("deadline", "9999-99-99"))[:4]

    return render_template(
        "dashboard.html",
        profile=profile,
        ranked=ranked,
        recommendations=recommendations,
        fully_eligible_count=fully_eligible_count,
        potential_count=potential_count,
        saved_ids=saved_ids,
        tracker_stats=tracker_stats,
        tracked_apps=tracked_apps[:3],  # latest 3
        upcoming_deadlines=upcoming_deadlines
    )


@app.route("/scholarships")
def scholarships():
    """Search and browse scholarships with multi-criteria filters."""
    profile = db.get_profile()
    saved_ids = db.get_saved_scholarship_ids()

    # Query parameters for server-side search / filtering fallback
    q = request.args.get("q", "").strip().lower()
    cat_filter = request.args.get("category", "").strip()
    level_filter = request.args.get("level", "").strip()
    state_filter = request.args.get("state", "").strip()
    income_filter = request.args.get("income", "").strip()

    filtered = []
    for s in SAMPLE_SCHOLARSHIPS:
        # Match search term
        if q and not (
            q in s["name"].lower() or
            q in s["provider"].lower() or
            q in s["description"].lower() or
            any(q in req.lower() for req in s["requirements_summary"])
        ):
            continue

        # Match category
        if cat_filter and cat_filter != "All":
            if cat_filter not in s.get("eligible_categories", []):
                continue

        # Match level
        if level_filter and level_filter != "All":
            if level_filter not in s.get("level", []):
                continue

        # Match state
        if state_filter and state_filter != "All":
            states = s.get("eligible_states", ["All"])
            if "All" not in states and state_filter not in states:
                continue

        # Match income filter
        if income_filter:
            try:
                max_val = float(income_filter)
                s_inc = s.get("max_annual_income")
                if s_inc is not None and s_inc < max_val:
                    continue
            except ValueError:
                pass

        # Evaluate match with current profile
        eval_result = evaluate_eligibility(profile, s)
        filtered.append({
            "scholarship": s,
            "evaluation": eval_result,
            "is_saved": s["id"] in saved_ids
        })

    # Sort so eligible/high-match items show first
    filtered.sort(key=lambda item: item["evaluation"]["match_score"], reverse=True)

    return render_template(
        "scholarships.html",
        scholarships_list=filtered,
        saved_ids=saved_ids,
        query=q,
        cat_filter=cat_filter,
        level_filter=level_filter,
        state_filter=state_filter,
        income_filter=income_filter,
        total_count=len(SAMPLE_SCHOLARSHIPS)
    )


@app.route("/scholarship/<scholarship_id>")
def scholarship_detail(scholarship_id):
    """Detailed view for a specific scholarship with eligibility breakdown."""
    scholarship = SCHOLARSHIPS_BY_ID.get(scholarship_id)
    if not scholarship:
        flash(f"Scholarship '{scholarship_id}' not found.", "error")
        return redirect(url_for("scholarships"))

    profile = db.get_profile()
    saved_ids = db.get_saved_scholarship_ids()
    is_saved = scholarship_id in saved_ids

    # Run full eligibility analysis
    evaluation = evaluate_eligibility(profile, scholarship)

    # Get tracking record if available
    tracked_apps = db.get_tracked_applications()
    app_record = next((a for a in tracked_apps if a["scholarship_id"] == scholarship_id), None)

    return render_template(
        "scholarship_detail.html",
        scholarship=scholarship,
        evaluation=evaluation,
        is_saved=is_saved,
        app_record=app_record
    )


@app.route("/eligibility", methods=["GET", "POST"])
def eligibility_checker():
    """Interactive eligibility checker allowing on-the-fly criteria checks."""
    profile = db.get_profile()
    selected_id = request.args.get("id") or request.form.get("scholarship_id")
    if not selected_id and SAMPLE_SCHOLARSHIPS:
        selected_id = SAMPLE_SCHOLARSHIPS[0]["id"]

    scholarship = SCHOLARSHIPS_BY_ID.get(selected_id, SAMPLE_SCHOLARSHIPS[0])

    # If POST, user may have customized testing inputs
    test_profile = dict(profile)
    if request.method == "POST":
        test_profile["name"] = request.form.get("name", profile.get("name", "")).strip()
        test_profile["level"] = request.form.get("level", profile.get("level", "Undergraduate"))
        test_profile["state"] = request.form.get("state", profile.get("state", "Karnataka"))
        test_profile["category"] = request.form.get("category", profile.get("category", "General"))
        test_profile["gender"] = request.form.get("gender", profile.get("gender", "Female"))

        try:
            test_profile["marks_percentage"] = float(request.form.get("marks_percentage", 0)) if request.form.get("marks_percentage") else None
        except ValueError:
            test_profile["marks_percentage"] = None

        try:
            test_profile["annual_income"] = float(request.form.get("annual_income", 0)) if request.form.get("annual_income") else None
        except ValueError:
            test_profile["annual_income"] = None

    evaluation = evaluate_eligibility(test_profile, scholarship)

    # Also compute ranked list for the selected test profile
    ranked_alternatives = rank_scholarships_for_profile(test_profile, SAMPLE_SCHOLARSHIPS)

    return render_template(
        "eligibility.html",
        selected_scholarship=scholarship,
        all_scholarships=SAMPLE_SCHOLARSHIPS,
        test_profile=test_profile,
        evaluation=evaluation,
        ranked_alternatives=ranked_alternatives[:5]
    )


@app.route("/profile", methods=["GET", "POST"])
def profile():
    """Student profile editor page with persistent SQLite storage."""
    if request.method == "POST":
        try:
            profile_data = {
                "name": request.form.get("name", ""),
                "email": request.form.get("email", ""),
                "marks_percentage": request.form.get("marks_percentage", ""),
                "cgpa": request.form.get("cgpa", ""),
                "course": request.form.get("course", ""),
                "level": request.form.get("level", "Undergraduate"),
                "field": request.form.get("field", "Engineering"),
                "state": request.form.get("state", "Karnataka"),
                "category": request.form.get("category", "General"),
                "gender": request.form.get("gender", "Female"),
                "annual_income": request.form.get("annual_income", ""),
                "study_year": request.form.get("study_year", "1st Year")
            }
            db.save_profile(profile_data)
            flash("Profile saved successfully! Your scholarship matches have been updated.", "success")
            return redirect(url_for("profile"))
        except Exception as e:
            flash(f"Error saving profile: {str(e)}", "error")

    current_profile = db.get_profile()
    # Rank matches based on saved profile
    matches = rank_scholarships_for_profile(current_profile, SAMPLE_SCHOLARSHIPS)

    return render_template(
        "profile.html",
        profile=current_profile,
        matches=matches
    )


@app.route("/tracker")
def tracker():
    """Application tracker with status pipeline and notes."""
    status_filter = request.args.get("status", "All")
    all_apps = db.get_tracked_applications()

    if status_filter != "All":
        apps = [a for a in all_apps if a["status"] == status_filter]
    else:
        apps = all_apps

    tracker_stats = db.get_tracker_stats()

    return render_template(
        "tracker.html",
        applications=apps,
        status_filter=status_filter,
        tracker_stats=tracker_stats,
        total_tracked=len(all_apps)
    )


@app.route("/tracker/update", methods=["POST"])
def tracker_update():
    """Updates status and notes for a tracked application."""
    app_id = request.form.get("app_id")
    status = request.form.get("status", "Saved")
    notes = request.form.get("notes", "")
    applied_date = request.form.get("applied_date", "")

    if app_id:
        try:
            db.update_application_details(int(app_id), status, notes, applied_date)
            flash("Application tracker record updated.", "success")
        except Exception as e:
            flash(f"Failed to update tracker: {str(e)}", "error")

    return redirect(request.referrer or url_for("tracker"))


@app.route("/tracker/delete/<int:app_id>", methods=["POST"])
def tracker_delete(app_id):
    """Deletes an application from the tracker."""
    try:
        db.delete_application(app_id)
        flash("Scholarship removed from application tracker.", "info")
    except Exception as e:
        flash(f"Error removing scholarship: {str(e)}", "error")
    return redirect(request.referrer or url_for("tracker"))


@app.route("/api/tracker/toggle", methods=["POST"])
def api_tracker_toggle():
    """AJAX endpoint to quickly toggle or save a scholarship."""
    data = request.get_json() or request.form
    scholarship_id = data.get("scholarship_id")
    status = data.get("status", "Saved")

    if not scholarship_id:
        return jsonify({"error": "scholarship_id required"}), 400

    scholarship = SCHOLARSHIPS_BY_ID.get(scholarship_id)
    if not scholarship:
        return jsonify({"error": "Scholarship not found"}), 404

    saved_ids = db.get_saved_scholarship_ids()
    if scholarship_id in saved_ids:
        # Toggle off
        db.remove_by_scholarship_id(scholarship_id)
        is_saved = False
        message = f"Removed '{scholarship['name']}' from tracker."
    else:
        # Add to tracker
        db.add_or_update_application(scholarship, status=status)
        is_saved = True
        message = f"Saved '{scholarship['name']}' to your tracker!"

    stats = db.get_tracker_stats()
    return jsonify({
        "success": True,
        "is_saved": is_saved,
        "message": message,
        "tracker_stats": stats
    })


@app.route("/sources")
def sources():
    """Official portals directory and methodology disclaimer."""
    return render_template(
        "sources.html",
        portals=OFFICIAL_PORTALS
    )


@app.route("/health")
def health():
    """Health check endpoint for Render / monitoring."""
    return jsonify({
        "status": "healthy",
        "app": "ScholarPath AI",
        "catalog_count": len(SAMPLE_SCHOLARSHIPS),
        "database": db.get_db_path(),
        "environment": "production" if os.environ.get("RENDER") else "development"
    })


# ---------------------------------------------------------------------------
# Dynamic Port Detection & Server Startup
# ---------------------------------------------------------------------------
def find_available_port(start_port=5000, max_port=5050):
    """Scans for an available TCP port starting from start_port."""
    for port in range(start_port, max_port + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("0.0.0.0", port))
                return port
            except OSError:
                continue
    return start_port


def open_browser(port):
    """Launches the default system web browser to the application URL in local mode."""
    url = f"http://127.0.0.1:{port}"
    print(f"\n[ScholarPath AI] Launching browser at {url} ...\n")
    try:
        opened = webbrowser.open(url)
        if not opened and sys.platform == "darwin":
            import subprocess
            subprocess.run(["open", url], check=False)
    except Exception as e:
        print(f"[ScholarPath AI] Note: {e}. Trying system open...")
        if sys.platform == "darwin":
            try:
                import subprocess
                subprocess.run(["open", url], check=False)
            except Exception:
                pass


if __name__ == "__main__":
    # In production (Render / Docker / Cloud), bind to 0.0.0.0 and use platform PORT
    host = os.environ.get("HOST", "0.0.0.0")
    env_port = os.environ.get("PORT")
    is_render = bool(os.environ.get("RENDER"))

    if env_port:
        try:
            port = int(env_port)
        except ValueError:
            port = 5000
    else:
        port = find_available_port(5000)

    url = f"http://{host}:{port}"

    print("=" * 65)
    print("  🎓 SCHOLARPATH AI — SCHOLARSHIP DASHBOARD & TRACKER")
    print(f"  ⚡ Listening on: {url} (Host: {host}, Port: {port})")
    print(f"  💾 SQLite Database: {db.get_db_path()}")
    print(f"  📂 Working directory: {os.path.abspath(os.path.dirname(__file__))}")
    print("=" * 65)

    # Only auto-open browser when running locally (not in cloud or headless container)
    if not is_render and not env_port:
        threading.Timer(1.2, open_browser, args=[port]).start()

    try:
        app.run(host=host, port=port, debug=False)
    except KeyboardInterrupt:
        print("\n[ScholarPath AI] Server stopped by user. Goodbye!")
        sys.exit(0)
