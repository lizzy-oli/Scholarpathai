"""
ScholarPath AI — Eligibility and Match Engine
Evaluates student profile criteria against scholarship requirements and produces
transparent explanations of why a student qualifies or does not qualify.
"""

def evaluate_eligibility(profile, scholarship):
    """
    Evaluates a single scholarship against a student's profile.
    Returns a comprehensive result dictionary with match score, verdict,
    per-criterion pass/fail statuses, and clear actionable explanations.
    """
    criteria = []
    hard_fails = 0
    soft_fails = 0
    total_checks = 0
    passed_checks = 0

    # 1. ACADEMIC MARKS / CGPA CHECK
    req_marks = scholarship.get("min_marks_percent")
    req_cgpa = scholarship.get("min_cgpa")
    stu_marks = profile.get("marks_percentage")
    stu_cgpa = profile.get("cgpa")

    # If student provided CGPA but not percentage
    if stu_cgpa and not stu_marks:
        stu_marks = round(stu_cgpa * 9.5, 1)
    elif stu_marks and not stu_cgpa:
        stu_cgpa = round(stu_marks / 9.5, 2)

    total_checks += 1
    if req_marks is not None:
        if stu_marks is not None:
            if stu_marks >= req_marks:
                passed_checks += 1
                diff = round(stu_marks - req_marks, 1)
                margin_str = f"+{diff}% above requirement" if diff > 0 else "Exact match"
                criteria.append({
                    "name": "Academic Marks",
                    "status": "pass",
                    "badge": "Met",
                    "required": f"Minimum {req_marks}% marks (or {req_cgpa or round(req_marks/9.5, 1)} CGPA)",
                    "actual": f"{stu_marks}% ({stu_cgpa or 'N/A'} CGPA)",
                    "explanation": f"Your academic performance meets the threshold ({margin_str})."
                })
            else:
                hard_fails += 1
                deficit = round(req_marks - stu_marks, 1)
                criteria.append({
                    "name": "Academic Marks",
                    "status": "fail",
                    "badge": "Not Met",
                    "required": f"Minimum {req_marks}% marks (or {req_cgpa or round(req_marks/9.5, 1)} CGPA)",
                    "actual": f"{stu_marks}% ({stu_cgpa or 'N/A'} CGPA)",
                    "explanation": f"Your score is {deficit}% below the minimum qualification cutoff."
                })
        else:
            soft_fails += 1
            criteria.append({
                "name": "Academic Marks",
                "status": "info",
                "badge": "Need Input",
                "required": f"Minimum {req_marks}% marks",
                "actual": "Not provided in profile",
                "explanation": "Please add your marks or CGPA to verify academic eligibility."
            })
    else:
        passed_checks += 1
        criteria.append({
            "name": "Academic Marks",
            "status": "pass",
            "badge": "No Cutoff",
            "required": "No minimum academic cutoff specified",
            "actual": f"{stu_marks}% ({stu_cgpa or 'N/A'} CGPA)" if stu_marks else "Any score",
            "explanation": "This scheme does not prescribe a rigid minimum percentage cutoff."
        })

    # 2. ANNUAL FAMILY INCOME CHECK
    max_income = scholarship.get("max_annual_income")
    stu_income = profile.get("annual_income")
    total_checks += 1

    if max_income is not None:
        if stu_income is not None:
            if stu_income <= max_income:
                passed_checks += 1
                margin = max_income - stu_income
                criteria.append({
                    "name": "Family Income Ceiling",
                    "status": "pass",
                    "badge": "Met",
                    "required": f"Gross income under ₹{max_income:,.0f} / year",
                    "actual": f"₹{stu_income:,.0f} / year",
                    "explanation": f"Your annual income is within the ₹{max_income:,.0f} ceiling (₹{margin:,.0f} under limit)."
                })
            else:
                hard_fails += 1
                excess = stu_income - max_income
                criteria.append({
                    "name": "Family Income Ceiling",
                    "status": "fail",
                    "badge": "Exceeded",
                    "required": f"Gross income under ₹{max_income:,.0f} / year",
                    "actual": f"₹{stu_income:,.0f} / year",
                    "explanation": f"Family income exceeds the maximum allowable cap by ₹{excess:,.0f}."
                })
        else:
            soft_fails += 1
            criteria.append({
                "name": "Family Income Ceiling",
                "status": "info",
                "badge": "Need Input",
                "required": f"Max ₹{max_income:,.0f} / year",
                "actual": "Not provided in profile",
                "explanation": "Provide your annual household income to confirm means eligibility."
            })
    else:
        passed_checks += 1
        criteria.append({
            "name": "Family Income Ceiling",
            "status": "pass",
            "badge": "No Limit",
            "required": "Pure merit / No income limit",
            "actual": f"₹{stu_income:,.0f} / year" if stu_income else "Any income",
            "explanation": "This is a merit or research-based award with no family income ceiling."
        })

    # 3. SOCIAL CATEGORY CHECK
    req_categories = scholarship.get("eligible_categories", ["General", "OBC", "SC", "ST", "EWS"])
    stu_cat = profile.get("category", "General")
    total_checks += 1

    if not req_categories or "All" in req_categories or set(req_categories) >= {"General", "OBC", "SC", "ST", "EWS"}:
        passed_checks += 1
        criteria.append({
            "name": "Applicant Category",
            "status": "pass",
            "badge": "Open to All",
            "required": "Open to all social categories (General, OBC, SC, ST, EWS)",
            "actual": f"{stu_cat}",
            "explanation": "All categories are welcome to apply."
        })
    else:
        if stu_cat in req_categories:
            passed_checks += 1
            criteria.append({
                "name": "Applicant Category",
                "status": "pass",
                "badge": "Met",
                "required": f"Reserved for: {', '.join(req_categories)}",
                "actual": f"{stu_cat}",
                "explanation": f"Your category ({stu_cat}) is explicitly eligible for this targeted scheme."
            })
        else:
            hard_fails += 1
            criteria.append({
                "name": "Applicant Category",
                "status": "fail",
                "badge": "Restricted",
                "required": f"Eligible categories: {', '.join(req_categories)}",
                "actual": f"{stu_cat}",
                "explanation": f"This affirmative action scheme is exclusively earmarked for {', '.join(req_categories)} candidates."
            })

    # 4. GENDER / INCLUSIVITY CHECK
    req_gender = scholarship.get("eligible_gender", "Any")
    stu_gender = profile.get("gender", "Any")
    total_checks += 1

    if req_gender in ["Any", "All", None]:
        passed_checks += 1
        criteria.append({
            "name": "Gender Eligibility",
            "status": "pass",
            "badge": "Open to All",
            "required": "Open to all genders",
            "actual": f"{stu_gender}",
            "explanation": "No gender restrictions apply."
        })
    elif req_gender.lower() == "female":
        if stu_gender.lower() in ["female", "woman", "girl"]:
            passed_checks += 1
            criteria.append({
                "name": "Gender Eligibility",
                "status": "pass",
                "badge": "Met",
                "required": "Female candidates only (Women in STEM / Girl child empowerment)",
                "actual": f"{stu_gender}",
                "explanation": "You meet the targeted women empowerment criteria."
            })
        elif stu_gender in ["Any", ""]:
            soft_fails += 1
            criteria.append({
                "name": "Gender Eligibility",
                "status": "info",
                "badge": "Women Only",
                "required": "Female candidates only",
                "actual": "Gender not specified",
                "explanation": "This scheme is dedicated to female scholars."
            })
        else:
            hard_fails += 1
            criteria.append({
                "name": "Gender Eligibility",
                "status": "fail",
                "badge": "Restricted",
                "required": "Exclusively for female students",
                "actual": f"{stu_gender}",
                "explanation": "This targeted program is only open to female students."
            })

    # 5. STATE / REGIONAL DOMICILE CHECK
    req_states = scholarship.get("eligible_states", ["All"])
    stu_state = profile.get("state", "All")
    total_checks += 1

    if "All" in req_states or not req_states:
        passed_checks += 1
        criteria.append({
            "name": "Domicile / State",
            "status": "pass",
            "badge": "Pan-India",
            "required": "All Indian States & UTs (Pan-India)",
            "actual": f"{stu_state or 'All'}",
            "explanation": "Students from all states and regions of India are eligible."
        })
    else:
        if stu_state in req_states:
            passed_checks += 1
            criteria.append({
                "name": "Domicile / State",
                "status": "pass",
                "badge": "Met",
                "required": f"Domicile of {', '.join(req_states)}",
                "actual": f"{stu_state}",
                "explanation": f"You hold required domicile status for {stu_state} state schemes."
            })
        elif stu_state in ["All", "", None]:
            soft_fails += 1
            criteria.append({
                "name": "Domicile / State",
                "status": "info",
                "badge": "Check Domicile",
                "required": f"Domicile of {', '.join(req_states)}",
                "actual": "State not specified",
                "explanation": f"Requires verifiable domicile certificate of {', '.join(req_states)}."
            })
        else:
            hard_fails += 1
            criteria.append({
                "name": "Domicile / State",
                "status": "fail",
                "badge": "Wrong State",
                "required": f"Must reside in {', '.join(req_states)}",
                "actual": f"{stu_state}",
                "explanation": f"This state government grant is only available to residents of {', '.join(req_states)}."
            })

    # 6. DEGREE LEVEL CHECK
    req_levels = scholarship.get("level", ["Undergraduate"])
    stu_level = profile.get("level", "Undergraduate")
    total_checks += 1

    if not req_levels or "All" in req_levels or stu_level in req_levels:
        passed_checks += 1
        criteria.append({
            "name": "Education Level",
            "status": "pass",
            "badge": "Met",
            "required": f"{', '.join(req_levels)}",
            "actual": f"{stu_level}",
            "explanation": f"Your current study level ({stu_level}) matches the target degree level."
        })
    else:
        hard_fails += 1
        criteria.append({
            "name": "Education Level",
            "status": "fail",
            "badge": "Level Mismatch",
            "required": f"Target level: {', '.join(req_levels)}",
            "actual": f"{stu_level}",
            "explanation": f"This scholarship is designated for {', '.join(req_levels)} students."
        })

    # COMPUTE OVERALL SCORE & VERDICT
    # A hard fail caps the score at max 45%
    raw_ratio = passed_checks / max(total_checks, 1)

    if hard_fails == 0 and soft_fails == 0:
        match_score = 98
        verdict = "High Match — Fully Eligible"
        verdict_class = "eligible"
        summary = (
            "Congratulations! Your profile satisfies all primary academic, income, domicile, and category criteria. "
            "You are strongly encouraged to prepare your verification documents and submit an application on the official portal."
        )
    elif hard_fails == 0 and soft_fails > 0:
        match_score = max(70, int(raw_ratio * 90))
        verdict = "Potential Match — Information Needed"
        verdict_class = "potential"
        summary = (
            "Your profile matches the available criteria, but some information (e.g. state domicile or family income) "
            "needs confirmation. Once verified against your official records, you may qualify."
        )
    elif hard_fails == 1:
        match_score = min(55, int(raw_ratio * 70))
        verdict = "Borderline / Criteria Gap"
        verdict_class = "gap"
        failed_item = next((c["name"] for c in criteria if c["status"] == "fail"), "one criterion")
        summary = (
            f"Your profile matches most conditions but does not satisfy the {failed_item} requirement. "
            "Review the specific gap below to determine if renewal, re-examination, or special exemptions apply."
        )
    else:
        match_score = max(20, min(40, int(raw_ratio * 50)))
        verdict = "Not Eligible"
        verdict_class = "ineligible"
        failed_items = [c["name"] for c in criteria if c["status"] == "fail"]
        summary = (
            f"Your profile does not satisfy multiple mandatory conditions ({', '.join(failed_items)}). "
            "We recommend focusing on other scholarship opportunities in the catalog where your credentials align better."
        )

    # ACTIONABLE NEXT STEPS
    actions = [
        "Verify your exact current academic year notification on the official portal.",
        "Check that your bank account is seeded with Aadhaar for Direct Benefit Transfer (DBT).",
        "Obtain authentic certified copies of income, marks, and domicile certificates from competent authorities."
    ]
    if hard_fails > 0:
        actions.insert(0, f"Focus on addressing the {criteria[0]['name']} gap if within your control.")

    return {
        "scholarship_id": scholarship["id"],
        "scholarship_name": scholarship["name"],
        "match_score": match_score,
        "verdict": verdict,
        "verdict_class": verdict_class,
        "is_eligible": hard_fails == 0,
        "hard_fails": hard_fails,
        "soft_fails": soft_fails,
        "passed_checks": passed_checks,
        "total_checks": total_checks,
        "summary": summary,
        "criteria": criteria,
        "recommended_actions": actions
    }


def rank_scholarships_for_profile(profile, scholarships):
    """
    Ranks all scholarships in catalog against the given profile.
    Returns list of tuples: (scholarship, evaluation_dict), sorted by match_score desc.
    """
    ranked = []
    for s in scholarships:
        ev = evaluate_eligibility(profile, s)
        ranked.append({
            "scholarship": s,
            "evaluation": ev,
            "match_score": ev["match_score"],
            "is_eligible": ev["is_eligible"],
            "verdict": ev["verdict"],
            "verdict_class": ev["verdict_class"]
        })

    # Sort primarily by match score descending, then by deadline
    ranked.sort(key=lambda x: x["match_score"], reverse=True)
    return ranked
