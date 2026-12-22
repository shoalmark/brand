import fs from "node:fs";
import path from "node:path";

const SOURCE_BASE = "/workspace/brand-comms-work/brand-bot-faces-refresh/repo-files";
const OUT_BASE = "/workspace/brand-comms-work/bot-face-animations";
const manifest = JSON.parse(fs.readFileSync(path.join(SOURCE_BASE, "avatars/manifest.json"), "utf8"));
const botFaces = manifest.avatars.filter((a) => a.category !== "org");

const STATES = ["rest", "wperson", "wbot", "waking", "working", "done", "unknown", "asleep", "declined"];
const THEMES = ["dark", "light"];
const GROK_SEATS = new Set(["brand-comms.planner", "brand-comms.designer", "brand-comms.go-to-market", "brand-comms.reviewer"]);

function getLocalAmp(id) {
  // Translate amplitude in local .sm-eyes coordinate space (~18 SVG units)
  if (id === "go" || id === "python") return 18;
  if (GROK_SEATS.has(id)) return 14;
  return 0.9;
}

function buildCss(state, theme, amp) {
  const isDark = theme === "dark";
  const monoRule = '.sm-badge-text { font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace; font-weight: 600; }';
  const reducedBase = [
    "@media (prefers-reduced-motion: reduce) {",
    "  .sm-head, .sm-eyes, .sm-eye, .sm-tile, .sm-cue, .sm-tick-1, .sm-tick-2, .sm-tick-3, .sm-dot-1, .sm-dot-2, .sm-dot-3, .sm-ray, .sm-z1, .sm-z2, .sm-check { animation: none !important; }",
    "  .sm-check { stroke-dashoffset: 0 !important; }",
    "  .sm-tick-1, .sm-tick-3, .sm-dot-1, .sm-dot-3 { opacity: 0.4 !important; }",
    "  .sm-tick-2, .sm-dot-2, .sm-ray, .sm-cue { opacity: 0.95 !important; }",
    "  .sm-z1 { opacity: 0.9 !important; } .sm-z2 { opacity: 0.55 !important; }",
    "}"
  ].join("\n");

  if (state === "rest") {
    return "<style>\n" + monoRule + "\n" +
      ".sm-eye { transform-box: fill-box; transform-origin: center; animation: sm-blink 5.2s ease-in-out infinite; }\n" +
      "@keyframes sm-blink { 0%, 89%, 100% { transform: scaleY(1); } 92.5% { transform: scaleY(0.14); } 95.5% { transform: scaleY(1); } }\n" +
      reducedBase + "\n</style>";
  }

  if (state === "wperson") {
    const baseOp = isDark ? "0.52" : "0.68";
    return "<style>\n" + monoRule + "\n" +
      ".sm-head { animation: sm-poise 2.4s ease-in-out infinite; }\n" +
      ".sm-eye { transform-box: fill-box; transform-origin: center; transform: scale(1.06); }\n" +
      ".sm-cue { animation: sm-beacon 2.4s ease-in-out infinite; }\n" +
      ".sm-tile { animation: sm-rim-wait 2.4s ease-in-out infinite; }\n" +
      "@keyframes sm-poise { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-14px); } }\n" +
      "@keyframes sm-beacon { 0%, 100% { opacity: 0.68; } 50% { opacity: 1; } }\n" +
      "@keyframes sm-rim-wait { 0%, 100% { stroke-opacity: " + baseOp + "; } 50% { stroke-opacity: 0.98; } }\n" +
      reducedBase + "\n</style>";
  }

  if (state === "wbot") {
    const rightShift = (amp * 1.05).toFixed(2);
    const softShift = (amp * 0.65).toFixed(2);
    return "<style>\n" + monoRule + "\n" +
      ".sm-eyes { animation: sm-glance 2.8s ease-in-out infinite; }\n" +
      ".sm-dot-1 { animation: sm-dot 1.8s ease-in-out infinite; }\n" +
      ".sm-dot-2 { animation: sm-dot 1.8s ease-in-out 0.25s infinite; }\n" +
      ".sm-dot-3 { animation: sm-dot 1.8s ease-in-out 0.5s infinite; }\n" +
      "@keyframes sm-glance { 0%, 100% { transform: translateX(" + softShift + "px); } 50% { transform: translateX(" + rightShift + "px); } }\n" +
      "@keyframes sm-dot { 0%, 100% { opacity: 0.3; } 45% { opacity: 1; } }\n" +
      reducedBase + "\n</style>";
  }

  if (state === "waking") {
    return "<style>\n" + monoRule + "\n" +
      ".sm-eye { transform-box: fill-box; transform-origin: center; animation: sm-widen 2.0s ease-out infinite; }\n" +
      ".sm-ray { animation: sm-wake 2.0s ease-out infinite; }\n" +
      "@keyframes sm-widen { 0% { transform: scale(0.92); } 30%, 75% { transform: scale(1.16); } 100% { transform: scale(1.0); } }\n" +
      "@keyframes sm-wake { 0% { opacity: 0.15; transform: translateY(8px); } 30%, 65% { opacity: 1; transform: translateY(0px); } 100% { opacity: 0.15; transform: translateY(4px); } }\n" +
      reducedBase + "\n</style>";
  }

  if (state === "working") {
    return "<style>\n" + monoRule + "\n" +
      ".sm-eye { transform-box: fill-box; transform-origin: center; transform: scaleY(0.72); }\n" +
      ".sm-eyes { animation: sm-scan 1.8s cubic-bezier(0.45, 0.05, 0.55, 0.95) infinite; }\n" +
      ".sm-head { animation: sm-cadence 1.8s ease-in-out infinite alternate; }\n" +
      ".sm-tick-1 { animation: sm-tick 1.8s steps(1, end) infinite; }\n" +
      ".sm-tick-2 { animation: sm-tick 1.8s steps(1, end) 0.3s infinite; }\n" +
      ".sm-tick-3 { animation: sm-tick 1.8s steps(1, end) 0.6s infinite; }\n" +
      "@keyframes sm-scan { 0%, 100% { transform: translateX(0px); } 22%, 34% { transform: translateX(" + amp + "px); } 66%, 78% { transform: translateX(-" + amp + "px); } }\n" +
      "@keyframes sm-cadence { from { transform: translateY(0px); } to { transform: translateY(-7px); } }\n" +
      "@keyframes sm-tick { 0%, 33% { opacity: 1; } 34%, 100% { opacity: 0.24; } }\n" +
      reducedBase + "\n</style>";
  }

  if (state === "done") {
    return "<style>\n" + monoRule + "\n" +
      ".sm-eye { transform-box: fill-box; transform-origin: center; transform: scaleY(0.62); }\n" +
      ".sm-check { stroke-dasharray: 180; stroke-dashoffset: 180; animation: sm-draw 0.55s cubic-bezier(0.22, 1, 0.36, 1) 0.1s forwards; }\n" +
      ".sm-tile { animation: sm-rim-done 0.5s ease-out forwards; }\n" +
      "@keyframes sm-draw { to { stroke-dashoffset: 0; } }\n" +
      "@keyframes sm-rim-done { from { stroke-opacity: 0.45; } to { stroke-opacity: 0.9; } }\n" +
      reducedBase + "\n</style>";
  }

  if (state === "unknown") {
    return "<style>\n" + monoRule + "\n" +
      ".sm-head { opacity: 0.58; }\n" +
      ".sm-eye { transform-box: fill-box; transform-origin: center; transform: scaleY(0.68); }\n" +
      ".sm-cue { animation: sm-unk 3.2s ease-in-out infinite; }\n" +
      "@keyframes sm-unk { 0%, 100% { opacity: 0.58; } 50% { opacity: 0.98; } }\n" +
      reducedBase + "\n</style>";
  }

  if (state === "asleep") {
    return "<style>\n" + monoRule + "\n" +
      ".sm-head { opacity: 0.78; animation: sm-breathe 3.8s ease-in-out infinite; }\n" +
      ".sm-eye { transform-box: fill-box; transform-origin: center; transform: scaleY(0.14); }\n" +
      ".sm-z1 { animation: sm-drift 3.8s ease-in-out infinite; }\n" +
      ".sm-z2 { animation: sm-drift 3.8s ease-in-out 1.4s infinite; }\n" +
      "@keyframes sm-breathe { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(10px); } }\n" +
      "@keyframes sm-drift { 0% { opacity: 0.25; transform: translate(0px, 10px); } 45% { opacity: 1; transform: translate(4px, 0px); } 100% { opacity: 0.25; transform: translate(8px, -10px); } }\n" +
      reducedBase + "\n</style>";
  }

  // declined
  return "<style>\n" + monoRule + "\n" +
    ".sm-head { animation: sm-jolt 2.6s linear infinite; }\n" +
    ".sm-eye { transform-box: fill-box; transform-origin: center; transform: scaleY(0.46); }\n" +
    "@keyframes sm-jolt { 0%, 15%, 100% { transform: translateX(0px); } 2.5% { transform: translateX(-16px); } 5.5% { transform: translateX(14px); } 8.5% { transform: translateX(-9px); } 11.5% { transform: translateX(5px); } 14% { transform: translateX(0px); } }\n" +
    reducedBase + "\n</style>";
}

function buildOverlay(state, theme) {
  const isDark = theme === "dark";
  if (state === "rest") return "";

  if (state === "wperson") {
    // Canonical ! badge in Direction B #ee92d4 human-boundary pink
    return '<g class="sm-cue" aria-hidden="true">' +
      '<rect x="754" y="114" width="156" height="156" rx="40" fill="#ee92d4"/>' +
      '<text class="sm-badge-text" x="832" y="232" text-anchor="middle" font-size="112" fill="#10202e">!</text>' +
      "</g>";
  }

  if (state === "wbot") {
    // Canonical three-dot peer badge (b-b)
    const bg = isDark ? "#d9e4ec" : "#10202e";
    const dot = isDark ? "#0d1720" : "#fbfbf7";
    return '<g class="sm-cue" aria-hidden="true">' +
      '<rect x="754" y="114" width="156" height="156" rx="40" fill="' + bg + '"/>' +
      '<rect class="sm-dot-1" x="782" y="180" width="24" height="24" rx="6" fill="' + dot + '"/>' +
      '<rect class="sm-dot-2" x="820" y="180" width="24" height="24" rx="6" fill="' + dot + '"/>' +
      '<rect class="sm-dot-3" x="858" y="180" width="24" height="24" rx="6" fill="' + dot + '"/>' +
      "</g>";
  }

  if (state === "waking") {
    // Canonical three geometric wake rays (.wk) above head
    const stroke = isDark ? "#bccd8f" : "#526214";
    return '<g class="sm-cue sm-ray" aria-hidden="true" fill="none" stroke="' + stroke + '" stroke-width="28" stroke-linecap="round">' +
      '<path d="M512 108v54M356 142l32 40M668 142l-32 40"/>' +
      "</g>";
  }

  if (state === "working") {
    const tickFill = isDark ? "#bccd8f" : "#526214";
    return '<g class="sm-cue" aria-hidden="true">' +
      '<rect class="sm-tick-1" x="336" y="114" width="96" height="44" rx="14" fill="' + tickFill + '"/>' +
      '<rect class="sm-tick-2" x="464" y="114" width="96" height="44" rx="14" fill="' + tickFill + '"/>' +
      '<rect class="sm-tick-3" x="592" y="114" width="96" height="44" rx="14" fill="' + tickFill + '"/>' +
      "</g>";
  }

  if (state === "done") {
    return '<g class="sm-cue" aria-hidden="true">' +
      '<rect x="754" y="114" width="156" height="156" rx="40" fill="#4fd1a1"/>' +
      '<path class="sm-check" d="M792 194l28 28 54-58" fill="none" stroke="#10202e" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>' +
      "</g>";
  }

  if (state === "unknown") {
    // Canonical ? badge with dashed rim (b-q)
    const bg = isDark ? "#0d1720" : "#fbfbf7";
    const fg = isDark ? "#d9e4ec" : "#10202e";
    return '<g class="sm-cue" aria-hidden="true">' +
      '<rect x="754" y="114" width="156" height="156" rx="40" fill="' + bg + '" stroke="' + fg + '" stroke-width="18" stroke-dasharray="28 18"/>' +
      '<text class="sm-badge-text" x="832" y="232" text-anchor="middle" font-size="108" fill="' + fg + '">?</text>' +
      "</g>";
  }

  if (state === "asleep") {
    // Canonical z badge + drifting second z in IBM Plex Mono (b-z + .zz)
    const bg = isDark ? "#233c54" : "#d8d4c3";
    const fg = isDark ? "#d9e4ec" : "#10202e";
    return '<g class="sm-cue" aria-hidden="true">' +
      '<rect x="754" y="114" width="156" height="156" rx="40" fill="' + bg + '"/>' +
      '<text class="sm-badge-text sm-z1" x="818" y="232" text-anchor="middle" font-size="96" fill="' + fg + '">z</text>' +
      '<text class="sm-badge-text sm-z2" x="872" y="176" text-anchor="middle" font-size="64" fill="' + fg + '">z</text>' +
      "</g>";
  }

  // declined: canonical horizontal bar — badge (b-x) in muted vermilion #d9534f
  return '<g class="sm-cue" aria-hidden="true">' +
    '<rect x="754" y="114" width="156" height="156" rx="40" fill="#d9534f"/>' +
    '<rect x="790" y="178" width="84" height="28" rx="10" fill="#fbfbf7"/>' +
    "</g>";
}

function instrumentBody(id, category, body, theme) {
  let out = body;
  if (theme === "light" && category === "apps") {
    out = out.replace(/fill="#bccd8f"/g, 'fill="#526214"');
    out = out.replace(/fill="#10202e"/g, 'fill="#fbfbf7"');
  }
  if (id === "go") {
    out = out.replace(
      '<circle cx="426" cy="458" r="36" fill="#10202e"/><circle cx="642" cy="458" r="36" fill="#10202e"/>',
      '<g class="sm-eyes"><circle class="sm-eye" cx="426" cy="458" r="36" fill="#10202e"/><circle class="sm-eye" cx="642" cy="458" r="36" fill="#10202e"/></g>'
    );
  } else if (id === "python") {
    out = out.replace(
      '<rect x="404" y="346" width="58" height="108" rx="29" fill="#fbfbf7"/><rect x="526" y="346" width="58" height="108" rx="29" fill="#fbfbf7"/>',
      '<g class="sm-eyes"><rect class="sm-eye" x="404" y="346" width="58" height="108" rx="29" fill="#fbfbf7"/><rect class="sm-eye" x="526" y="346" width="58" height="108" rx="29" fill="#fbfbf7"/></g>'
    );
  } else if (GROK_SEATS.has(id)) {
    const eyeRegex = /(<rect [^>]*transform="rotate\([^"]+\)"\/>)(<rect [^>]*transform="rotate\([^"]+\)"\/>)/;
    const m = out.match(eyeRegex);
    if (!m) throw new Error("Could not match rotated eyes for " + id);
    const wrapEye = (tag) => {
      const rot = tag.match(/transform="(rotate\([^"]+\))"/)[1];
      const clean = tag.replace(/\s*transform="rotate\([^"]+\)"/, "").replace("<rect ", '<rect class="sm-eye" ');
      return '<g transform="' + rot + '">' + clean + "</g>";
    };
    out = out.replace(eyeRegex, '<g class="sm-eyes">' + wrapEye(m[1]) + wrapEye(m[2]) + "</g>");
  } else {
    const eyeFill = (theme === "light" && category === "apps") ? "#fbfbf7" : "#10202e";
    const pair = '<rect x="14.1" y="17.2" width="3.5" height="5.8" rx="1.75" fill="' + eyeFill + '"/><rect x="22.4" y="17.2" width="3.5" height="5.8" rx="1.75" fill="' + eyeFill + '"/>';
    if (!out.includes(pair)) throw new Error("Could not match standard eyes for " + id);
    const wrapped = '<g class="sm-eyes"><rect class="sm-eye" x="14.1" y="17.2" width="3.5" height="5.8" rx="1.75" fill="' + eyeFill + '"/><rect class="sm-eye" x="22.4" y="17.2" width="3.5" height="5.8" rx="1.75" fill="' + eyeFill + '"/></g>';
    out = out.replace(pair, wrapped);
  }
  return '<g class="sm-head">' + out + "</g>";
}

// Clean previous svg/ tree so only the 9 canonical states exist
fs.rmSync(path.join(OUT_BASE, "svg"), { recursive: true, force: true });

let generated = 0;
for (const theme of THEMES) {
  for (const state of STATES) {
    for (const face of botFaces) {
      const raw = fs.readFileSync(path.join(SOURCE_BASE, face.svg), "utf8");
      const titleMatch = raw.match(/<title>[\s\S]*?<\/title>/);
      const descMatch = raw.match(/<desc>[\s\S]*?<\/desc>/);
      const metaMatch = raw.match(/<metadata>[\s\S]*?<\/metadata>/);
      const afterTile = raw.split(/<rect x="56" y="56"[^>]+>/)[1].replace(/<\/svg>\s*$/, "");
      const tileFill = theme === "dark" ? "#15293d" : face.tile_light;
      let tileStroke = theme === "dark" ? face.accent_colour : (face.category === "apps" ? "#526214" : "#10202e");
      let strokeOpacity = theme === "dark" ? "0.58" : "0.42";
      let extraStrokeAttr = "";
      if (state === "wperson") { tileStroke = "#ee92d4"; strokeOpacity = "0.85"; }
      if (state === "waking") { tileStroke = theme === "dark" ? "#bccd8f" : "#526214"; strokeOpacity = "0.82"; }
      if (state === "done") { tileStroke = "#4fd1a1"; strokeOpacity = "0.85"; }
      if (state === "unknown") { tileStroke = theme === "dark" ? "#d9e4ec" : "#10202e"; strokeOpacity = "0.62"; extraStrokeAttr = ' stroke-dasharray="44 28"'; }
      if (state === "asleep") { strokeOpacity = theme === "dark" ? "0.35" : "0.28"; }
      if (state === "declined") { tileStroke = "#d9534f"; strokeOpacity = "0.88"; }
      const css = buildCss(state, theme, getLocalAmp(face.id));
      const headGroup = instrumentBody(face.id, face.category, afterTile, theme);
      const overlay = buildOverlay(state, theme);
      const titleTag = titleMatch ? titleMatch[0].replace("</title>", " · " + state + " (" + theme + ")</title>") : "<title>" + face.id + " · " + state + " (" + theme + ")</title>";
      const descTag = descMatch ? descMatch[0] : "";
      const metaTag = metaMatch ? metaMatch[0] : "";
      const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024" data-bot="' + face.id + '" data-state="' + state + '" data-theme="' + theme + '">' +
        titleTag + descTag + metaTag + css +
        '<rect class="sm-tile" x="56" y="56" width="912" height="912" rx="184" fill="' + tileFill + '" stroke="' + tileStroke + '" stroke-width="24" stroke-opacity="' + strokeOpacity + '"' + extraStrokeAttr + "/>" +
        headGroup + overlay + "</svg>\n";
      for (const forbidden of ["linearGradient", "radialGradient", "<filter", "drop-shadow", "feDropShadow"]) {
        if (svg.includes(forbidden)) throw new Error("Forbidden token " + forbidden + " in " + face.id);
      }
      const relPath = path.join("svg", theme, state, face.category, face.id + ".svg");
      const fullPath = path.join(OUT_BASE, relPath);
      fs.mkdirSync(path.dirname(fullPath), { recursive: true });
      fs.writeFileSync(fullPath, svg, "utf8");
      generated++;
    }
  }
}

const indexEntries = botFaces.map((face) => ({
  id: face.id,
  display_name: face.display_name,
  category: face.category,
  kind: face.kind,
  accent_colour: face.accent_colour,
  tile_dark: face.tile_dark,
  tile_light: face.tile_light,
  attribution: face.id === "go" ? "Go gopher design by Renee French, licensed under CC BY 4.0." : undefined
}));

fs.writeFileSync(
  path.join(OUT_BASE, "animations-manifest.json"),
  JSON.stringify({ version: 2, canonical_spec: "shoalmark/org design/bot-icon-sets/README.md", faces_count: botFaces.length, states: STATES, themes: THEMES, svg_count: generated, faces: indexEntries }, null, 2) + "\n",
  "utf8"
);
console.log("Generated " + generated + " animated SVGs (" + botFaces.length + " faces x " + STATES.length + " canonical states x " + THEMES.length + " themes).");
