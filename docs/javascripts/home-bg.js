// Faint terminal illustration on the home page only.
// A terminal window (or a laptop with the terminal on its screen) sits in
// the free space to the right of the content and slowly types Linux
// commands. It is added when the home page is shown and removed on every
// other page, including after instant navigation. It pauses while the tab
// is hidden, and shows the full session without typing if the visitor
// prefers reduced motion.
//
// STYLE picks the look: "terminal" (just the window) or "laptop".
(function () {
  const STYLE = "laptop";

  const PROMPT = "dave@labs:~$ ";
  const SESSION = [
    { cmd: "virsh list --all", out: [
      " Id   Name          State",
      " 1    debian-lab    running",
      " 2    rocky-lab     running",
      " -    ubuntu-test   shut off",
    ] },
    { cmd: "ip -br addr show br0", out: [
      "br0    UP    192.168.122.1/24",
    ] },
    { cmd: "systemctl is-active prometheus", out: [
      "active",
    ] },
    { cmd: "tofu plan -out lab.plan", out: [
      "Plan: 3 to add, 0 to change, 0 to destroy.",
    ] },
    { cmd: "df -h / | tail -1", out: [
      "/dev/vda1   58G   21G   35G  38% /",
    ] },
    { cmd: "uptime -p", out: [
      "up 41 days, 6 hours, 12 minutes",
    ] },
  ];
  const MAX_LINES = 13;

  const root = document.documentElement;
  const motionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
  let wrap = null;
  let screen = null;
  let timer = 0;
  let lines = [];
  let step = 0;
  let typed = 0;
  let phase = "type";

  function isHomePage() {
    const logo = document.querySelector(".md-header__button.md-logo");
    if (!logo) return false;
    const home = new URL(logo.href, location.href).pathname.replace(/index\.html$/, "");
    const here = location.pathname.replace(/index\.html$/, "");
    return home === here;
  }

  function el(tag, cls, text) {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text) node.textContent = text;
    return node;
  }

  function buildTerminal() {
    const term = el("div", "pt-term");
    const bar = el("div", "pt-term__bar");
    bar.append(el("span"), el("span"), el("span"), el("em", "", "dave@labs: ~"));
    screen = el("pre", "pt-term__screen");
    term.append(bar, screen);
    return term;
  }

  function build() {
    wrap = el("div", "pt-home-bg pt-home-bg--" + STYLE);
    wrap.setAttribute("aria-hidden", "true");
    if (STYLE === "laptop") {
      const lid = el("div", "pt-laptop__lid");
      lid.append(el("i", "pt-laptop__cam"), buildTerminal());
      wrap.append(lid, el("div", "pt-laptop__base"));
    } else {
      wrap.append(buildTerminal());
    }
    document.body.prepend(wrap);
  }

  // ---------- rendering ----------

  function render(cursor) {
    const shown = lines.slice(-MAX_LINES);
    screen.textContent = "";
    shown.forEach((line, i) => {
      const row = el("div");
      if (line.prompt) {
        row.append(el("b", "", PROMPT), document.createTextNode(line.text));
        if (cursor && i === shown.length - 1) row.append(el("u", "", " "));
      } else {
        row.append(el("span", "", line.text));
      }
      screen.append(row);
    });
  }

  function fullSession() {
    lines = [];
    SESSION.forEach((s) => {
      lines.push({ prompt: true, text: s.cmd });
      s.out.forEach((o) => lines.push({ text: o }));
    });
    lines.push({ prompt: true, text: "" });
  }

  function tick() {
    const s = SESSION[step];
    let delay;
    if (phase === "type") {
      // type the command into the open prompt (always the last line)
      typed++;
      lines[lines.length - 1].text = s.cmd.slice(0, typed);
      if (typed >= s.cmd.length) {
        phase = "output";
        delay = 600;
      } else {
        delay = 70 + Math.random() * 90;
      }
    } else {
      s.out.forEach((o) => lines.push({ text: o }));
      lines.push({ prompt: true, text: "" });
      lines = lines.slice(-MAX_LINES);
      phase = "type";
      typed = 0;
      step = (step + 1) % SESSION.length;
      delay = 2200;
    }
    render(true);
    timer = setTimeout(tick, delay);
  }

  function play() {
    clearTimeout(timer);
    if (!wrap) return;
    if (motionQuery.matches) {
      fullSession();
      render(true);
      return;
    }
    if (!document.hidden) timer = setTimeout(tick, 400);
  }

  // ---------- lifecycle ----------

  function start() {
    if (wrap) return;
    build();
    root.classList.add("pt-home");
    lines = [{ prompt: true, text: "" }];
    step = 0;
    typed = 0;
    phase = "type";
    render(true);
    play();
  }

  function stop() {
    if (!wrap) return;
    clearTimeout(timer);
    wrap.remove();
    wrap = null;
    screen = null;
    root.classList.remove("pt-home");
  }

  function update() {
    if (isHomePage()) start();
    else stop();
  }

  document.addEventListener("visibilitychange", play);
  motionQuery.addEventListener("change", play);

  if (typeof document$ !== "undefined") {
    document$.subscribe(update);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", update);
  } else {
    update();
  }
})();
