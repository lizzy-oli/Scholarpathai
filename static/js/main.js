/**
 * ScholarPath AI — Interactive Frontend JavaScript
 * Handles live search & filter, bookmarking via AJAX, tracker updates, and modals.
 */

document.addEventListener("DOMContentLoaded", () => {
  // Mobile Sidebar Toggle
  const mobileToggle = document.getElementById("mobileToggle");
  const sidebar = document.getElementById("sidebar");
  const sidebarBackdrop = document.getElementById("sidebarBackdrop");

  if (mobileToggle && sidebar) {
    mobileToggle.addEventListener("click", () => {
      sidebar.classList.toggle("open");
      if (sidebarBackdrop) sidebarBackdrop.classList.toggle("active");
    });

    if (sidebarBackdrop) {
      sidebarBackdrop.addEventListener("click", () => {
        sidebar.classList.remove("open");
        sidebarBackdrop.classList.remove("active");
      });
    }
  }

  // Toast Notification System
  window.showToast = function (message, type = "success") {
    let container = document.getElementById("toastContainer");
    if (!container) {
      container = document.createElement("div");
      container.id = "toastContainer";
      container.className = "toast-container";
      document.body.appendChild(container);
    }

    const toast = document.createElement("div");
    toast.className = `toast ${type}`;
    const icon = type === "success" ? "✓" : "ℹ";
    toast.innerHTML = `<span style="font-weight:800; font-size:16px;">${icon}</span> <span>${message}</span>`;

    container.appendChild(toast);

    setTimeout(() => {
      toast.style.opacity = "0";
      toast.style.transform = "translateY(10px)";
      toast.style.transition = "all 0.3s ease";
      setTimeout(() => toast.remove(), 300);
    }, 3500);
  };

  // Bookmark / Tracker Toggle Button Handlers
  document.querySelectorAll(".js-toggle-save").forEach((btn) => {
    btn.addEventListener("click", async (e) => {
      e.preventDefault();
      const scholarshipId = btn.getAttribute("data-id");
      if (!scholarshipId) return;

      btn.disabled = true;

      try {
        const response = await fetch("/api/tracker/toggle", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "X-Requested-With": "XMLHttpRequest"
          },
          body: JSON.stringify({ scholarship_id: scholarshipId })
        });

        const data = await response.json();
        if (data.success) {
          if (data.is_saved) {
            btn.classList.add("saved");
            btn.innerHTML = "★";
            btn.setAttribute("title", "Saved in tracker — click to remove");
          } else {
            btn.classList.remove("saved");
            btn.innerHTML = "☆";
            btn.setAttribute("title", "Save to application tracker");
          }

          // Update sidebar tracker badge if present
          const badge = document.getElementById("sidebarTrackerBadge");
          if (badge && data.tracker_stats) {
            badge.textContent = data.tracker_stats.total;
          }

          showToast(data.message, "success");
        } else {
          showToast(data.error || "Could not update tracker", "error");
        }
      } catch (err) {
        console.error("Tracker toggle failed", err);
        showToast("Error updating tracker", "error");
      } finally {
        btn.disabled = false;
      }
    });
  });

  // Client-side Instant Filter for Scholarships List
  const searchInput = document.getElementById("liveSearchInput");
  const categorySelect = document.getElementById("filterCategory");
  const levelSelect = document.getElementById("filterLevel");
  const stateSelect = document.getElementById("filterState");
  const incomeSelect = document.getElementById("filterIncome");
  const cardsContainer = document.getElementById("scholarshipsContainer");
  const countDisplay = document.getElementById("resultsCountDisplay");

  if (cardsContainer && searchInput) {
    const cards = Array.from(cardsContainer.querySelectorAll(".scholarship-card"));

    function applyLiveFilters() {
      const q = searchInput.value.trim().toLowerCase();
      const cat = categorySelect ? categorySelect.value : "All";
      const lvl = levelSelect ? levelSelect.value : "All";
      const st = stateSelect ? stateSelect.value : "All";
      const inc = incomeSelect ? incomeSelect.value : "";

      let visibleCount = 0;

      cards.forEach((card) => {
        const title = card.getAttribute("data-name") || "";
        const provider = card.getAttribute("data-provider") || "";
        const desc = card.getAttribute("data-desc") || "";
        const cardCats = (card.getAttribute("data-categories") || "").split(",");
        const cardLevels = (card.getAttribute("data-levels") || "").split(",");
        const cardStates = (card.getAttribute("data-states") || "").split(",");
        const cardMaxInc = parseFloat(card.getAttribute("data-income")) || Infinity;

        // Query match
        const matchesQuery = !q || title.includes(q) || provider.includes(q) || desc.includes(q);

        // Category match
        const matchesCat = cat === "All" || cardCats.includes("All") || cardCats.includes(cat);

        // Level match
        const matchesLvl = lvl === "All" || cardLevels.includes("All") || cardLevels.includes(lvl);

        // State match
        const matchesState = st === "All" || cardStates.includes("All") || cardStates.includes(st);

        // Income match
        let matchesInc = true;
        if (inc) {
          const filterIncVal = parseFloat(inc);
          if (cardMaxInc !== Infinity && cardMaxInc < filterIncVal) {
            matchesInc = false;
          }
        }

        if (matchesQuery && matchesCat && matchesLvl && matchesState && matchesInc) {
          card.style.display = "flex";
          visibleCount++;
        } else {
          card.style.display = "none";
        }
      });

      if (countDisplay) {
        countDisplay.textContent = `Showing ${visibleCount} of ${cards.length} scholarships`;
      }

      // No results notice
      let noRes = document.getElementById("noResultsNotice");
      if (visibleCount === 0) {
        if (!noRes) {
          noRes = document.createElement("div");
          noRes.id = "noResultsNotice";
          noRes.className = "card";
          noRes.style.gridColumn = "1/-1";
          noRes.style.textAlign = "center";
          noRes.style.padding = "48px 24px";
          noRes.innerHTML = `
            <div style="font-size: 38px; margin-bottom: 12px;">🔍</div>
            <h3 style="margin-bottom: 8px;">No matching scholarships found</h3>
            <p style="color: var(--text-muted); margin-bottom: 18px;">Try loosening your search terms or filter criteria.</p>
            <button class="btn btn-secondary" onclick="resetFilters()">Reset All Filters</button>
          `;
          cardsContainer.appendChild(noRes);
        } else {
          noRes.style.display = "block";
        }
      } else if (noRes) {
        noRes.style.display = "none";
      }
    }

    // Attach event listeners for real-time reactivity
    searchInput.addEventListener("input", applyLiveFilters);
    if (categorySelect) categorySelect.addEventListener("change", applyLiveFilters);
    if (levelSelect) levelSelect.addEventListener("change", applyLiveFilters);
    if (stateSelect) stateSelect.addEventListener("change", applyLiveFilters);
    if (incomeSelect) incomeSelect.addEventListener("change", applyLiveFilters);

    window.resetFilters = function () {
      searchInput.value = "";
      if (categorySelect) categorySelect.value = "All";
      if (levelSelect) levelSelect.value = "All";
      if (stateSelect) stateSelect.value = "All";
      if (incomeSelect) incomeSelect.value = "";
      applyLiveFilters();
    };
  }

  // Application Tracker Edit Modal
  window.openEditModal = function (appId, status, notes, appliedDate) {
    const modal = document.getElementById("editTrackerModal");
    if (!modal) return;

    document.getElementById("modalAppId").value = appId;
    document.getElementById("modalStatus").value = status;
    document.getElementById("modalNotes").value = notes || "";
    document.getElementById("modalAppliedDate").value = appliedDate || "";

    modal.classList.add("active");
  };

  window.closeEditModal = function () {
    const modal = document.getElementById("editTrackerModal");
    if (modal) modal.classList.remove("active");
  };

  // Close modal when clicking outside
  const modal = document.getElementById("editTrackerModal");
  if (modal) {
    modal.addEventListener("click", (e) => {
      if (e.target === modal) closeEditModal();
    });
  }

  // Auto dismiss flash alerts after 4 seconds
  setTimeout(() => {
    document.querySelectorAll(".alert").forEach((el) => {
      el.style.opacity = "0";
      el.style.transform = "translateY(-6px)";
      el.style.transition = "all 0.3s ease";
      setTimeout(() => el.remove(), 300);
    });
  }, 4500);
});
