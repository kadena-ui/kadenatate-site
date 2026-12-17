/* Journal motion: one small player for every moving figure in the Journal. No libraries.
   A scene is a set of stops. draw(p) paints any moment, p running from 0 to the last stop.
   Nothing long plays by itself. Reduced-motion readers step through stills. */
(() => {
  const calm = matchMedia("(prefers-reduced-motion:reduce)");
  const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  const label2 = (b, on) => b.textContent = on ? "Pause" : "Play";
  window.JournalMotion = {
    ease,
    calm: () => calm.matches,
    // How far stop n has arrived, 0 to 1, eased
    q: (p, n) => ease(Math.max(0, Math.min(1, p - n + 1))),
    // A short move after a tap. Reduced-motion readers get the end state at once.
    tween(ms, paint) { if (calm.matches) return paint(1); const t = performance.now();
      const f = n => { const k = Math.min(1, (n - t) / ms); paint(ease(k)); if (k < 1) requestAnimationFrame(f) }; requestAnimationFrame(f) },
    // A looping picture. Runs only while on screen, always has a Pause button.
    loop(id, { seconds, still = 0, draw }) {
      const fig = document.getElementById(id), b = fig.querySelector("[data-play]"); let t = still, on = !calm.matches, seen = false, raf = 0, last = 0;
      const f = n => { if (last) t = (t + (n - last) / 1000) % seconds; last = n; draw(t); raf = requestAnimationFrame(f) };
      const sync = () => { cancelAnimationFrame(raf); last = 0; if (on && seen) raf = requestAnimationFrame(f); label2(b, on) };
      b.addEventListener("click", () => { on = !on; sync() });
      new IntersectionObserver(e => { seen = e[0].isIntersecting; sync() }, { threshold: .25 }).observe(fig);
      draw(still); label2(b, on); return { seek: x => { on = false; t = x; sync(); draw(x) } };
    },
    // A picture that moves only as the reader scrolls
    scroll(id, draw) {
      const fig = document.getElementById(id); if (calm.matches) return draw(1), { seek: draw };
      let held = false; const f = () => { if (held) return; const r = fig.getBoundingClientRect(), y = (r.top + r.height / 2) / innerHeight;
        draw(Math.max(0, Math.min(1, (.82 - y) / .42))) };
      addEventListener("scroll", f, { passive: true }); addEventListener("resize", f); f(); return { seek: x => { held = true; draw(x) } };
    },
    scene(id, { captions, move = 1.1, hold = 3.1, draw }) {
      const fig = document.getElementById(id), cap = fig.querySelector(".mo-cap"),
        play = fig.querySelector("[data-play]"), dots = fig.querySelector(".mo-dots"), last = captions.length - 1;
      let p = 0, at = 0, raf = 0, on = false, t0 = 0, from = 0;
      dots.innerHTML = captions.map((c, i) => `<button type="button" aria-label="Step ${i + 1} of ${last + 1}"></button>`).join("");
      const show = i => { at = i; cap.textContent = captions[i];
        [...dots.children].forEach((d, j) => j === i ? d.setAttribute("aria-current", "step") : d.removeAttribute("aria-current")) };
      const label = () => play.textContent = on ? "Pause" : p >= last ? "Play again" : p > 0 ? "Keep going" : "Play";
      const stop = () => { on = false; cancelAnimationFrame(raf); label() };
      const go = (to, then) => { cancelAnimationFrame(raf); show(to); from = p; t0 = performance.now();
        if (calm.matches) { p = to; draw(p); return then && then() }
        const f = n => { const k = Math.min(1, (n - t0) / (move * 1000)); p = from + (to - from) * k; draw(p, ease);
          k < 1 ? raf = requestAnimationFrame(f) : then && then() };
        raf = requestAnimationFrame(f) };
      const wait = () => { if (at >= last) return stop(); const t = performance.now();
        const f = n => n - t < hold * 1000 ? raf = requestAnimationFrame(f) : go(at + 1, wait); raf = requestAnimationFrame(f) };
      play.addEventListener("click", () => {
        if (on) return stop();
        if (calm.matches) { go(at >= last ? 0 : at + 1); play.textContent = at >= last ? "Start over" : "Next step"; return }
        if (p >= last) { p = 0; at = 0; draw(0, ease) }
        on = true; label(); p === at ? go(Math.min(at + 1, last), wait) : go(at, wait) });
      dots.addEventListener("click", e => { const i = [...dots.children].indexOf(e.target); if (i > -1) { stop(); go(i, label) } });
      show(0); draw(0, ease); if (calm.matches) play.textContent = "Next step";
      return { seek: i => { stop(); p = i; show(i); draw(i, ease) }, redraw: () => draw(p, ease) };
    }
  };
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("go"); io.unobserve(e.target) } }), { threshold: .5 });
  document.querySelectorAll(".mo-type").forEach(el => io.observe(el));
})();
