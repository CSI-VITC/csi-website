from pathlib import Path

ROOT = Path(__file__).resolve().parent

def replace_once(path: str, old: str, new: str) -> None:
    file = ROOT / path
    content = file.read_text(encoding="utf-8")
    if old not in content:
        raise SystemExit(f"Could not find the expected text in {path}. No further changes made.")
    file.write_text(content.replace(old, new, 1), encoding="utf-8")
    print(f"Updated {path}")

replace_once(
    "index.html",
    '''        <h1 id="hero-headline">Engineering<br><span class="grad">the Unseen.</span></h1>
        <div class="typed" aria-label="Learn, build and collaborate"><span class="p">&gt;</span><span class="t">learn &amp;&amp; build &amp;&amp; collaborate</span><span class="c" aria-hidden="true"></span></div>
        <p class="lead">A student-led computing community at VIT Chennai where learners, builders, and designers come together to learn, build, and collaborate.</p>''',
    '''        <h1 id="hero-headline">Built by students.<br><span class="grad">Driven by curiosity.</span></h1>
        <div class="typed" aria-label="Learn, build and collaborate"><span class="p">&gt;</span><span class="t">learn / build / collaborate</span></div>
        <p class="lead">A place at VIT Chennai to explore technology, work on ideas with other students, and turn what you learn into things people can use.</p>'''
)

replace_once(
    "index.html",
    '''      <div class="card">
          <div class="m">// next up</div>
          <div><span class="k">const</span> <span class="v">events</span> = "workshops, talks";</div>
          <div><a href="events.html">See Events →</a></div>
        </div>''',
    '''      <div class="card">
          <div class="m">WHAT WE DO</div>
          <div>Workshops, build sessions, hackathons and conversations with people in tech.</div>
          <div><a href="events.html">Explore CSI events →</a></div>
        </div>'''
)

replace_once(
    "assets/js/csi-crawler-init.js",
    "speed: isSmall ? 1.04 : 1.44,",
    "speed: isSmall ? 1.8 : 2.1,"
)

css_path = ROOT / "assets/css/enhance.css"
css = css_path.read_text(encoding="utf-8")
if "CSI visual refresh: real chapter photography" in css:
    raise SystemExit("The visual refresh is already present in assets/css/enhance.css.")
css += r'''

/* CSI visual refresh: real chapter photography, calmer surfaces, quicker motion. */
.hero {
  background: #0b1118;
  isolation: isolate;
}
.hero-liquid-stage { display: none !important; }
.hero::before {
  content: "";
  position: absolute;
  inset: 0;
  z-index: 0;
  background:
    linear-gradient(90deg, rgba(5,10,16,.96) 0%, rgba(5,10,16,.86) 44%, rgba(5,10,16,.42) 100%),
    linear-gradient(0deg, rgba(5,10,16,.56), transparent 48%),
    url("../img/origin-2026/origin-audience-wide.webp") center 44% / cover no-repeat;
  pointer-events: none;
}
.hero-main, .ticker { position: relative; z-index: 2; }
.hero-copy { animation-duration: .42s !important; }
.orbit-col { animation-duration: .48s !important; }
.grad {
  background: none !important;
  color: #8bd8d1 !important;
  animation: none !important;
}
.typed .t {
  width: auto !important;
  animation: none !important;
  overflow: visible !important;
}
.typed .c { display: none !important; }
.orbit-col .orbit {
  width: clamp(280px, 34vw, 440px);
  height: clamp(220px, 27vw, 340px);
  border: 1px solid rgba(255,255,255,.22);
  border-radius: 16px;
  overflow: hidden;
  background:
    linear-gradient(0deg, rgba(5,10,16,.58), rgba(5,10,16,.04)),
    url("../img/origin-2026/origin-award-stage.webp") center / cover no-repeat;
  box-shadow: 0 18px 48px rgba(0,0,0,.28);
  animation: none !important;
}
.orbit-col .ring, .orbit-col .arc, .orbit-col .core { display: none !important; }
.orbit-col .orbit::after {
  content: "CSI ORIGIN 2026";
  position: absolute;
  left: 18px;
  bottom: 16px;
  color: #fff;
  font: 600 11px/1.2 "JetBrains Mono", monospace;
  letter-spacing: .16em;
  text-shadow: 0 2px 12px rgba(0,0,0,.8);
}
.ident { text-align: left !important; align-self: flex-start; }
.ident small { color: #a8c8c5 !important; letter-spacing: .13em !important; }
.ident h2 span { color: #8bd8d1 !important; }
.card {
  background: rgba(12,20,27,.82) !important;
  border: 1px solid rgba(255,255,255,.18) !important;
  border-radius: 10px !important;
  box-shadow: none !important;
  backdrop-filter: none !important;
}
.card .m { color: #8bd8d1 !important; letter-spacing: .12em; }
.card .k, .card .v { color: #d7e4e2 !important; }
.card a { color: #9be2d8 !important; }
.ticker div { animation-duration: 15s !important; }
.ticker { background: rgba(5,10,16,.82) !important; }
.csi-hd .brand-logo-img { animation: none !important; }
.csi-spot { display: none !important; }

/* Faster page reveals and hover feedback; no long blur-in sequences. */
.csi-motion-reveal {
  filter: none !important;
  transition:
    opacity .32s ease,
    transform .32s cubic-bezier(.2,.75,.25,1) !important;
  transform: translate3d(0,12px,0);
}
.csi-motion-reveal.csi-motion-visible { transform: none; }
.page-enter .panel-header,
.page-enter .about-bento-row,
.page-enter .card-grid,
.page-enter .site-footer-strip {
  animation-duration: .38s !important;
  animation-delay: 0s !important;
}
.tech-card, [data-tilt-card], .nav-link, .btn, .form-submit {
  transition-duration: .16s !important;
}
@media (max-width: 820px) {
  .orbit-col .orbit {
    width: min(86vw, 420px);
    height: clamp(210px, 62vw, 300px);
  }
  .ident { align-self: center; text-align: center !important; }
}
@media (prefers-reduced-motion: reduce) {
  .hero-copy, .orbit-col, .ticker div { animation: none !important; }
  .csi-motion-reveal { opacity: 1; transform: none; }
}
'''
css_path.write_text(css, encoding="utf-8")
print("Updated assets/css/enhance.css")
print("Refresh applied. Review the changes before committing.")
