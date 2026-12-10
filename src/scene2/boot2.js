// Scene two's lifecycle — Autonomous AI Universe
// Smoothly activates the interactive cards, cybernetic avatar,
// and technical matrices when scrolled into view.

export async function initUniverse() {
  const section = document.getElementById('universe');
  if (!section) return null;
  const veil = document.getElementById('uniVeil');

  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (e.isIntersecting) {
        section.classList.add('is-on');
        if (veil) veil.style.opacity = '0';
      }
    }
  }, { threshold: 0.15 });

  io.observe(section);

  return { ok: true };
}
