// Light motion layer: scroll reveal, metric count-up, header shadow.
// Progressive enhancement: content is visible without JS and with reduced motion.
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

const selectors = [
  ".hero__in > *", ".page-hero .container > div > *", ".page-hero .container > .media",
  ".head", ".heading", ".grid > *", ".split > *", ".about__top > *", ".about__row > *",
  ".metrics__head > *", ".why__in > *", ".why__grid > *", ".ind > *", ".ind__grid > *",
  ".faqs > *", ".roles > *", ".steps > li", ".results > li", ".points > li", ".ticks li",
  ".layout > *", ".cta .inner > *", ".logos", ".glyphs", "[data-reveal]", ".trust .container > *",
].join(",");

if (!reduce && "IntersectionObserver" in window) {
  const targets: HTMLElement[] = [];
  document.querySelectorAll<HTMLElement>(selectors).forEach((el) => {
    if (el.parentElement?.closest(".reveal")) return; // avoid nested double-animation
    const sibs = el.parentElement ? Array.from(el.parentElement.children) : [];
    const i = Math.max(0, sibs.indexOf(el));
    el.style.setProperty("--d", `${Math.min(i, 5) * 90}ms`);
    el.classList.add("reveal");
    targets.push(el);
  });
  const io = new IntersectionObserver(
    (entries) => entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }),
    { threshold: 0.12, rootMargin: "0px 0px -6% 0px" },
  );
  targets.forEach((t) => io.observe(t));
} else {
  document.documentElement.classList.remove("js");
}

// Count-up for metric numbers (e.g. "12+", "92%").
if (!reduce && "IntersectionObserver" in window) {
  const counters = document.querySelectorAll<HTMLElement>(".metric strong");
  const io2 = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target as HTMLElement;
      io2.unobserve(el);
      const m = (el.dataset.final ?? "").match(/^(\d+)(.*)$/);
      if (!m) return;
      const end = Number(m[1]), suffix = m[2], t0 = performance.now(), dur = 1200;
      const tick = (t: number) => {
        const p = Math.min(1, (t - t0) / dur), eased = 1 - Math.pow(1 - p, 3);
        el.textContent = `${Math.round(end * eased)}${suffix}`;
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
  }, { threshold: 0.4 });
  counters.forEach((el) => {
    const final = el.textContent?.trim() ?? "";
    const m = final.match(/^(\d+)(.*)$/);
    if (!m) return;
    el.dataset.final = final;
    el.textContent = `0${m[2]}`;
    io2.observe(el);
  });
}

// Soft shadow on the header after scrolling.
const header = document.querySelector<HTMLElement>(".site-header");
const onScroll = () => header?.classList.toggle("scrolled", window.scrollY > 8);
window.addEventListener("scroll", onScroll, { passive: true });
onScroll();
