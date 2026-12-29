// Data and build checks for Gateway Atlas. Run: node --test tests/*.test.js
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const read = (f) => fs.readFileSync(path.join(__dirname, "..", f), "utf8");
const template = read("src/template.html");
const page = read("index.html");
const world = JSON.parse(read("src/geo/atlas_geo.json"));
const europe = JSON.parse(read("src/geo/europe_geo.json"));

// Pull the page's own data tables out of the built script, without running the page.
const script = page.match(/<script>\s*(const GEO[\s\S]*?)<\/script>/)[1];
const data = script.slice(0, script.indexOf("/* map */"));
const { S, C, ORDER, TAG } = vm.runInNewContext(`${data.replace(/^const \$ .*$/m, "")}\n;({ S, C, ORDER, TAG })`, {});
const cities = Object.entries(C);

test("index.html was rebuilt after the last template or map change", () => {
  let built = template;
  for (const [key, value] of [["__GRAT__", world.grat], ["__LAND__", world.land], ["__EULAND__", europe.land]]) built = built.split(key).join(value);
  // The two city tables are JSON, so compare everything except those two lines.
  const strip = (s) => s.replace(/^const (EU)?GEO = .*$/gm, "");
  assert.ok(strip(built) === strip(page), "index.html is out of date. Run: python3 src/build.py");
});

test("all eleven sister cities are listed once, each with a tab and a place on a map", () => {
  assert.equal(cities.length, 11);
  assert.deepEqual([...ORDER].sort(), Object.keys(C).sort());
  for (const [k] of cities) assert.ok(world.cities[k] || europe.cities[k], `${k} has no map position`);
});

test("every fact, place and timeline entry cites a source that exists", () => {
  for (const [k, c] of cities) {
    const groups = { bond: c.bondSrc, facts: c.factSrc, ...Object.fromEntries(c.places.map((p) => [p.name, p.src])) };
    (c.timeline || []).forEach(([year, , src]) => { groups[`timeline ${year}`] = src; });
    if (c.now) groups.now = c.nowSrc;
    for (const [what, src] of Object.entries(groups)) {
      assert.ok(src && src.length, `${k}: ${what} has no source`);
      for (const s of src) assert.ok(S[s], `${k}: ${what} cites unknown source "${s}"`);
    }
  }
});

test("every source has a title and an https link", () => {
  for (const [k, [title, url]] of Object.entries(S)) {
    assert.ok(title.length > 5, `${k} needs a title`);
    assert.equal(new URL(url).protocol, "https:", `${k} needs an https link`);
  }
});

test("every place has a known access label and says something about access or the visit", () => {
  for (const [k, c] of cities) {
    assert.ok(c.places.length, `${k} has no places`);
    for (const p of c.places) {
      assert.ok(TAG[p.tag], `${k}: ${p.name} has unknown access label "${p.tag}"`);
      assert.ok(p.t.length > 20, `${k}: ${p.name} needs a description`);
    }
  }
});

test("copy uses identity-first language", () => {
  assert.doesNotMatch(page.replace(/Commission on People with Disabilities/g, ""), /people with disabilit|person with (a )?disabilit|wheelchair[- ]bound/i);
});
