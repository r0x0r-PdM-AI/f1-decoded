document.addEventListener("DOMContentLoaded", () => {
  const track = document.getElementById("ticker-track");
  const content = document.getElementById("ticker-content");

  if (!track || !content) return;

  // Duplicate content for seamless loop
  const clone = content.cloneNode(true);
  track.appendChild(clone);

  let resumeTimer = null;

  const clearResumeTimer = () => {
    if (resumeTimer !== null) {
      clearTimeout(resumeTimer);
      resumeTimer = null;
    }
  };

  const scheduleResume = () => {
    clearResumeTimer();
    resumeTimer = setTimeout(() => {
      track.classList.remove("ticker-paused");
      resumeTimer = null;
    }, 2500);
  };

  // Hover pause
  track.addEventListener("mouseenter", () => {
    clearResumeTimer();
    track.classList.add("ticker-paused");
  });

  track.addEventListener("mouseleave", () => {
    scheduleResume();
  });

  // Touch pause
  track.addEventListener("touchstart", () => {
    clearResumeTimer();
    track.classList.add("ticker-paused");
  });

  track.addEventListener("touchend", () => {
    scheduleResume();
  });
});
