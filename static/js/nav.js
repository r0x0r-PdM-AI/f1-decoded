const navToggle = document.getElementById("nav-toggle");
const navLinks = document.getElementById("nav-links");

if (navToggle && navLinks) {
  const renderHamburger = () => {
    navToggle.innerHTML = `
      <span class="block w-6 h-0.5 bg-silver-400"></span>
      <span class="block w-6 h-0.5 bg-silver-400"></span>
      <span class="block w-6 h-0.5 bg-silver-400"></span>
    `;
  };

  const renderClose = () => {
    navToggle.innerHTML = '<span class="text-xl text-silver-400">×</span>';
  };

  navToggle.addEventListener("click", () => {
    navLinks.classList.toggle("nav-open");
    navToggle.classList.toggle("is-open");

    if (navToggle.classList.contains("is-open")) {
      renderClose();
      return;
    }

    renderHamburger();
  });

  const navAnchors = navLinks.querySelectorAll("a");
  navAnchors.forEach((anchor) => {
    anchor.addEventListener("click", () => {
      navLinks.classList.remove("nav-open");
      navToggle.classList.remove("is-open");
      renderHamburger();
    });
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth >= 1024) {
      navLinks.classList.remove("nav-open");
      if (navToggle.classList.contains("is-open")) {
        navToggle.classList.remove("is-open");
        renderHamburger();
      }
    }
  });
}

const mainNav = document.getElementById('main-nav');
if (mainNav) {
  window.addEventListener('scroll', () => {
    mainNav.classList.toggle('scrolled', window.scrollY > 10);
  });
}
