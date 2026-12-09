const toggleBtn = document.getElementById("toggle-menu-btn");

toggleBtn.addEventListener("click", () => {
  // Intentional starter bug: wrong element ID ("catering-panel-old" instead of "catering-panel")
  const panel = document.getElementById("catering-panel-old");
  const isHidden = panel.classList.toggle("hidden");
  toggleBtn.textContent = isHidden ? "Show Catering Menu" : "Hide Catering Menu";
});
