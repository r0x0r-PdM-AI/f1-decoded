document.addEventListener("DOMContentLoaded", () => {
  const previousRace = document.querySelector('[data-status="previous"]');
  if (previousRace) {
    previousRace.scrollIntoView({ behavior: "smooth", block: "start" });
  }
});
