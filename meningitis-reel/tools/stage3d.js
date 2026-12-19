// 3D stage: brain + meninges, microbes, spine. Pure function of time t (seconds, film time).
// P (chapters, cues, labels) is injected by build.py above this file.
(function () {
  const W = 1080, H = 1920;
  const canvas = document.getElementById("st-canvas");
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(W, H, false);
  renderer.setClearColor(0x000000, 0);
  renderer.localClippingEnabled = true;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;

  const scene = new THREE.Scene();
  const cam = new THREE.PerspectiveCamera(26, W / H, 0.1, 200);
  scene.add(new THREE.HemisphereLight(0xffffff, 0xb9d3d8, 1.1));
  const key = new THREE.DirectionalLight(0xfff1e0, 2.2); key.position.set(4, 6, 6); scene.add(key);
  const rim = new THREE.DirectionalLight(0xa8e6ff, 1.4); rim.position.set(-6, 2, -5); scene.add(rim);
  const fill = new THREE.DirectionalLight(0xffffff, 0.5); fill.position.set(-3, -4, 4); scene.add(fill);

  // ---------- helpers ----------
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const smooth = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
  const ramp = (t, t0, d) => smooth((t - t0) / d);
  const lerp = (a, b, k) => a + (b - a) * k;
  function rng(seed) { return function () { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let r = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r; return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; }
  const E = new THREE.Vector3(1.0, 0.82, 1.18);           // brain ellipsoid radii (x side, y up, z front-back)
  const RED = new THREE.Color("#d62839");

  // ---------- brain ----------
  function brainGeo() {
    const g = new THREE.SphereGeometry(1, 220, 160);
    const p = g.attributes.position, v = new THREE.Vector3();
    for (let i = 0; i < p.count; i++) {
      v.fromBufferAttribute(p, i).normalize();
      const n = v;
      // folded ridges (gyri) from warped sine fields
      const a = Math.sin(13 * n.x + 3.0 * Math.sin(5 * n.z + 1.3) + 1.7 * Math.sin(4 * n.y));
      const b = Math.sin(12 * n.z + 2.6 * Math.sin(6 * n.x) + 2.1 * Math.sin(5 * n.y + 0.4));
      const c = Math.sin(11 * n.y + 2.4 * Math.sin(6 * n.z + 2.0));
      let d = 0.032 * (1 - Math.abs(a * b)) + 0.02 * (1 - Math.abs(c)) - 0.02;
      d -= 0.13 * Math.exp(-(n.x * n.x) / 0.0018) * smooth((n.y + 0.35) / 0.4);   // midline fissure
      d -= 0.05 * Math.exp(-Math.pow(n.y + 0.05 - 0.25 * n.z, 2) / 0.004) * smooth((Math.abs(n.x) - 0.45) / 0.3) * smooth((n.z + 0.1) / 0.3); // lateral sulcus
      p.setXYZ(i, n.x * E.x * (1 + d), n.y * E.y * (1 + d), n.z * E.z * (1 + d));
    }
    g.computeVertexNormals();
    return g;
  }
  function ellGeo(seg = 96) { const g = new THREE.SphereGeometry(1, seg, seg * 0.75); g.scale(E.x, E.y, E.z); return g; }

  const brainG = new THREE.Group(); scene.add(brainG);
  const brainMat = new THREE.MeshStandardMaterial({ color: "#e7a3a8", roughness: 0.55, metalness: 0, emissive: "#000000" });
  const brain = new THREE.Mesh(brainGeo(), brainMat); brainG.add(brain);
  const cereb = new THREE.Mesh(new THREE.SphereGeometry(0.42, 64, 48), new THREE.MeshStandardMaterial({ color: "#dc959b", roughness: 0.6 }));
  cereb.scale.set(1.25, 0.7, 0.9); cereb.position.set(0, -0.6, -0.72); brainG.add(cereb);
  const stemMat = new THREE.MeshStandardMaterial({ color: "#e9b9b2", roughness: 0.6 });
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.13, 1.5, 32), stemMat);
  stem.position.set(0, -1.25, -0.35); stem.rotation.x = -0.18; brainG.add(stem);
  const stemSheath = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.22, 1.5, 32, 1, true),
    new THREE.MeshStandardMaterial({ color: "#9fb9c1", roughness: 0.7, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false }));
  stemSheath.position.copy(stem.position); stemSheath.rotation.copy(stem.rotation); brainG.add(stemSheath);

  // clipping (world space): removes the wedge x>k and z>k that faces the camera
  const cut = (k) => [new THREE.Plane(new THREE.Vector3(-1, 0, 0), k), new THREE.Plane(new THREE.Vector3(0, 0, -1), k)];
  const duraCut = cut(9), arachCut = cut(9);

  const piaMat = new THREE.MeshStandardMaterial({ color: "#d9707c", roughness: 0.4, transparent: true, opacity: 0, depthWrite: false });
  const pia = new THREE.Mesh(brain.geometry, piaMat); pia.scale.setScalar(1.012); pia.renderOrder = 1; brainG.add(pia);
  const csfMat = new THREE.MeshPhysicalMaterial({ color: "#8fd6ff", roughness: 0.1, transparent: true, opacity: 0, depthWrite: false, emissive: "#3aa7d8", emissiveIntensity: 0 });
  const csf = new THREE.Mesh(ellGeo(), csfMat); csf.scale.setScalar(1.08); csf.renderOrder = 2; brainG.add(csf);
  const arachMat = new THREE.MeshBasicMaterial({ color: "#5aa6ae", wireframe: true, transparent: true, opacity: 0, clippingPlanes: arachCut, clipIntersection: true });
  const arachG = new THREE.IcosahedronGeometry(1, 7); arachG.scale(E.x, E.y, E.z);
  const arach = new THREE.Mesh(arachG, arachMat); arach.scale.setScalar(1.11); arach.renderOrder = 3; brainG.add(arach);
  const arachSkinMat = new THREE.MeshStandardMaterial({ color: "#dff1f3", transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false, clippingPlanes: arachCut, clipIntersection: true });
  const arachSkin = new THREE.Mesh(ellGeo(), arachSkinMat); arachSkin.scale.setScalar(1.105); arachSkin.renderOrder = 3; brainG.add(arachSkin);
  const duraMat = new THREE.MeshStandardMaterial({ color: "#a9c3ca", roughness: 0.65, transparent: true, opacity: 0, side: THREE.DoubleSide, clippingPlanes: duraCut, clipIntersection: true });
  const dura = new THREE.Mesh(ellGeo(128), duraMat); dura.scale.setScalar(1.17); dura.renderOrder = 4; brainG.add(dura);
  const layerBase = { pia: new THREE.Color("#d9707c"), arach: new THREE.Color("#5aa6ae"), dura: new THREE.Color("#a9c3ca"), skin: new THREE.Color("#dff1f3") };

  // ---------- microbes ----------
  function virus() {
    const g = new THREE.Group();
    g.add(new THREE.Mesh(new THREE.IcosahedronGeometry(0.2, 1), new THREE.MeshStandardMaterial({ color: "#2aa6a0", roughness: 0.35, flatShading: true })));
    const tips = new THREE.IcosahedronGeometry(0.2, 0).attributes.position, v = new THREE.Vector3(), seen = new Set();
    const spikeM = new THREE.MeshStandardMaterial({ color: "#f2c14e", roughness: 0.4 });
    for (let i = 0; i < tips.count; i++) {
      v.fromBufferAttribute(tips, i); const key = v.toArray().map((x) => x.toFixed(3)).join(); if (seen.has(key)) continue; seen.add(key);
      const s = new THREE.Mesh(new THREE.SphereGeometry(0.045, 16, 12), spikeM); s.position.copy(v).multiplyScalar(1.45); g.add(s);
      const st = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.1, 6), spikeM); st.position.copy(v).multiplyScalar(1.2);
      st.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), v.clone().normalize()); g.add(st);
    }
    return g;
  }
  const bactMat = new THREE.MeshStandardMaterial({ color: "#b8325f", roughness: 0.45, emissive: "#3a0010", emissiveIntensity: 0.4 });
  function bact() {     // diplococcus: two kidney-shaped cocci face to face
    const g = new THREE.Group();
    for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.1, 32, 24), bactMat); m.scale.set(0.8, 1, 1); m.position.x = s * 0.085; g.add(m); }
    return g;
  }
  const R1 = rng(7), germs = [];
  const germG = new THREE.Group(); brainG.add(germG);
  for (let i = 0; i < 34; i++) {
    let dir;
    do { dir = new THREE.Vector3(R1() * 2 - 1, R1() * 2 - 1, R1() * 2 - 1).normalize(); } while (dir.x + dir.z < 0.35 || dir.y < -0.5);
    const target = dir.clone().multiply(E).multiplyScalar(1.075 + R1() * 0.02);
    const start = dir.clone().multiplyScalar(2.3 + R1() * 0.9).add(new THREE.Vector3(R1() - 0.5, (R1() - 0.5) * 0.6, R1() - 0.5));
    const m = bact(); m.scale.setScalar(0.55 + R1() * 0.25); germG.add(m);
    germs.push({ m, target, start, delay: R1() * 1.3, spin: R1() * 6, ph: R1() * 6.28 });
  }
  const showV = virus(); showV.scale.setScalar(1.9); scene.add(showV);
  const showB = bact(); showB.scale.setScalar(2.4); scene.add(showB);

  // ---------- spine ----------
  const spine = new THREE.Group(); scene.add(spine);
  const boneM = new THREE.MeshStandardMaterial({ color: "#efe4d0", roughness: 0.65 });
  const discM = new THREE.MeshStandardMaterial({ color: "#8ec3cf", roughness: 0.5 });
  const N = 5, GAP = 0.72;
  for (let i = 0; i < N; i++) {
    const y = (i - (N - 1) / 2) * GAP;
    const body = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.58, 0.46, 48), boneM); body.position.set(0, y, 0); spine.add(body);
    const arch = new THREE.Mesh(new THREE.TorusGeometry(0.36, 0.1, 16, 32, Math.PI), boneM);
    arch.rotation.x = Math.PI / 2; arch.rotation.z = Math.PI; arch.position.set(0, y, -0.52); spine.add(arch);
    const sp = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.3, 0.85), boneM); sp.position.set(0, y - 0.08, -1.25); sp.rotation.x = 0.35; spine.add(sp);
    for (const s of [-1, 1]) { const tp = new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.16, 0.18), boneM); tp.position.set(s * 0.62, y, -0.62); spine.add(tp); }
    if (i < N - 1) { const disc = new THREE.Mesh(new THREE.CylinderGeometry(0.54, 0.54, 0.2, 48), discM); disc.position.set(0, y + GAP / 2, 0); spine.add(disc); }
  }
  const sacM = new THREE.MeshPhysicalMaterial({ color: "#7cc8ee", roughness: 0.15, transparent: true, opacity: 0.55, depthWrite: false });
  const sac = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, N * GAP + 0.6, 32), sacM); sac.position.set(0, 0, -0.52); sac.renderOrder = 2; spine.add(sac);
  const cordM = new THREE.MeshStandardMaterial({ color: "#f0b9b0", roughness: 0.5 });
  const cordLen = 1.7;
  const cord = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.05, cordLen, 24), cordM);
  cord.position.set(0, (N * GAP + 0.6) / 2 - cordLen / 2, -0.52); spine.add(cord);
  const nerveM = new THREE.MeshStandardMaterial({ color: "#f3d2a8", roughness: 0.6 });
  for (let j = 0; j < 7; j++) {
    const a = (j / 7) * Math.PI * 2, r = 0.07 + (j % 2) * 0.04;
    const nv = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 2.3, 6), nerveM);
    nv.position.set(Math.cos(a) * r, cord.position.y - cordLen / 2 - 1.1, -0.52 + Math.sin(a) * r); spine.add(nv);
  }
  const needle = new THREE.Group(); spine.add(needle);
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 2.6, 12), new THREE.MeshStandardMaterial({ color: "#c9d2d6", metalness: 0.6, roughness: 0.3 }));
  shaft.rotation.x = Math.PI / 2; shaft.position.z = -1.3; needle.add(shaft);
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.4, 20), new THREE.MeshStandardMaterial({ color: "#007e8a", roughness: 0.4 }));
  hub.rotation.x = Math.PI / 2; hub.position.z = -2.7; needle.add(hub);
  const drop = new THREE.Mesh(new THREE.SphereGeometry(0.06, 16, 12), new THREE.MeshStandardMaterial({ color: "#5fc0f0", emissive: "#2a8fc0", emissiveIntensity: 0.6 })); needle.add(drop);
  const NEEDLE_Y = (1 - (N - 1) / 2) * GAP + GAP / 2 - 0.1;   // between the 2nd and 3rd vertebrae from the bottom

  // ---------- labels (HTML, positioned from projected 3D anchors) ----------
  const labels = P.labels.map((L) => ({ ...L, el: document.getElementById(L.id), line: document.getElementById(L.id + "-ln"), dot: document.getElementById(L.id + "-dt") }));
  const tmp = new THREE.Vector3();
  function anchorWorld(L) {
    if (L.space === "brain") { tmp.set(L.a[0], L.a[1], L.a[2]); return brainG.localToWorld(tmp); }
    if (L.space === "spine") { tmp.set(L.a[0], L.a[1], L.a[2]); return spine.localToWorld(tmp); }
    if (L.space === "germ") { tmp.copy(germs[L.a[0]].m.position); return germG.localToWorld(tmp); }
    if (L.space === "needle") { tmp.set(L.a[0], L.a[1], L.a[2]); return needle.localToWorld(tmp); }
    return tmp.set(L.a[0], L.a[1], L.a[2]);
  }

  function setCam(az, el, d, ty, offY) {
    cam.position.set(d * Math.cos(el) * Math.sin(az), ty + d * Math.sin(el), d * Math.cos(el) * Math.cos(az));
    cam.lookAt(0, ty, 0);
    cam.setViewOffset(W, H, 0, offY, W, H);
    cam.updateMatrixWorld();
  }

  const C = P.ch;     // chapter: [start, end]
  const Q = P.cue;    // named cue times (film seconds)
  function inCh(t, k) { return t >= C[k][0] && t < C[k][1]; }

  function renderAt(t) {
    const brainOn = inCh(t, "what") || inCh(t, "layers") || inCh(t, "infect");
    const microOn = inCh(t, "cause");
    const spineOn = inCh(t, "diagnose");
    brainG.visible = brainOn; showV.visible = showB.visible = microOn; spine.visible = spineOn;
    canvas.style.opacity = brainOn || microOn || spineOn ? 1 : 0;

    if (brainOn) {
      const w0 = C.what[0];
      // whole-object entrance
      const ent = ramp(t, w0, 0.7);
      brainG.scale.setScalar(lerp(0.75, 1, ent));
      // turn: slow spin during "what", settle to 0 for the cutaway
      const settle = ramp(t, C.layers[0] - 0.6, 1.2);
      brainG.rotation.y = lerp(-0.9 + 0.22 * (t - w0), 0, settle);
      brainG.rotation.x = lerp(0.05, 0, settle);
      // layers fade in on "meninges"
      const lp = ramp(t, Q.meninges, 0.5), la = ramp(t, Q.meninges + 0.25, 0.5), ld = ramp(t, Q.meninges + 0.5, 0.6);
      const duraFull = ramp(t, C.layers[0], 0.4);
      piaMat.opacity = 0.5 * lp; csfMat.opacity = 0.22 * la; arachMat.opacity = 0.55 * la; arachSkinMat.opacity = 0.18 * la;
      duraMat.opacity = lerp(0.5 * ld, 1, duraFull); duraMat.transparent = duraMat.opacity < 0.99; duraMat.depthWrite = !duraMat.transparent;
      stemSheath.material.opacity = 0.45 * ld;
      // the cut opens, outer layer cut deepest
      const open = ramp(t, Q.dura - 0.5, 1.1);
      duraCut.forEach((p) => (p.constant = lerp(3, -0.3, open)));
      arachCut.forEach((p) => (p.constant = lerp(3, -0.06, ramp(t, Q.arachnoid - 0.4, 0.9))));
      // CSF glows on its cue
      csfMat.emissiveIntensity = 0.9 * ramp(t, Q.csf, 0.5) * (inCh(t, "infect") ? 0.6 : 1);
      csfMat.opacity = Math.max(csfMat.opacity, 0.22 + 0.18 * ramp(t, Q.csf, 0.5));
      // germs swim into the fluid
      germG.visible = t >= Q.germs - 0.2;
      for (const g of germs) {
        const k = smooth((t - Q.germs - g.delay) / 1.6);
        g.m.position.lerpVectors(g.start, g.target, k);
        g.m.position.y += 0.03 * Math.sin(3 * t + g.ph) * k;
        g.m.rotation.set(g.spin + t * 1.3, g.spin * 0.7 + t, 0);
      }
      // swelling
      const sw = ramp(t, Q.swell, 0.7), pulse = sw * (0.5 + 0.5 * Math.sin((t - Q.swell) * 6.0));
      dura.scale.setScalar(1.17 * (1 + 0.045 * sw + 0.012 * pulse));
      arach.scale.setScalar(1.11 * (1 + 0.04 * sw)); arachSkin.scale.setScalar(1.105 * (1 + 0.04 * sw));
      pia.scale.setScalar(1.012 * (1 + 0.02 * sw));
      duraMat.color.copy(layerBase.dura).lerp(RED, 0.75 * sw);
      arachMat.color.copy(layerBase.arach).lerp(RED, 0.8 * sw);
      piaMat.color.copy(layerBase.pia).lerp(RED, 0.6 * sw);
      brainMat.emissive.setRGB(0.35 * pulse, 0.02 * pulse, 0.04 * pulse);
      // camera: wide 3/4 view, then dive towards the cut
      const dive = ramp(t, C.layers[0] - 0.3, 2.0);
      const back = ramp(t, Q.swell - 0.3, 1.2);
      setCam(lerp(0.55, 0.78, dive), lerp(0.12, 0.28, dive), lerp(17, 14, dive) + 1.5 * back, lerp(-0.35, 0.0, dive), 240);
    }

    if (microOn) {
      const u = t - C.cause[0];
      setCam(0, 0, 17, 0, 260);
      const vIn = ramp(t, Q.viruses - 0.2, 0.6), bIn = ramp(t, Q.bacteria - 0.2, 0.6);
      showV.position.set(-1.15, 0.62, 0); showV.scale.setScalar(1.9 * vIn); showV.rotation.set(0.4 + u * 0.5, u * 0.7, 0);
      showB.position.set(-1.15, -0.42, 0); showB.scale.setScalar(2.4 * bIn); showB.rotation.set(0.3, u * 0.9, 0.5 + u * 0.3);
    }

    if (spineOn) {
      const u = t - C.diagnose[0];
      spine.rotation.y = 0.0; spine.scale.setScalar(lerp(0.85, 1, ramp(t, C.diagnose[0], 0.6)));
      setCam(lerp(1.05, 1.35, smooth(u / 7)), 0.12, 27, 0, 240);
      const ins = ramp(t, Q.needle - 0.1, 1.4);
      needle.position.set(0, NEEDLE_Y, lerp(-3.6, -0.5, ins));
      // drop of fluid travels back up the needle (twice)
      const fl = (t - Q.fluid) / 1.1;
      drop.visible = fl > 0 && fl < 2;
      const f = fl - Math.floor(fl);
      drop.position.set(0, 0, lerp(0, -2.5, smooth(f)));
    }

    renderer.render(scene, cam);

    // labels
    for (const L of labels) {
      const a = clamp((t - L.t0) / 0.25) * clamp((L.t1 - t) / 0.2);
      L.el.style.opacity = a; L.line.style.opacity = a; L.dot.style.opacity = a;
      if (a <= 0) continue;
      const p = anchorWorld(L).project(cam);
      const ax = ((p.x + 1) / 2) * W, ay = ((1 - p.y) / 2) * H;
      const bx = L.x + (L.side === "r" ? 0 : L.w), by = L.y + 26;
      L.line.setAttribute("x1", bx); L.line.setAttribute("y1", by); L.line.setAttribute("x2", ax); L.line.setAttribute("y2", ay);
      L.dot.setAttribute("cx", ax); L.dot.setAttribute("cy", ay);
    }
  }

  window.addEventListener("hf-seek", (e) => renderAt(e.detail.time));
  renderer.compile(scene, cam);
  renderAt(0);
})();
