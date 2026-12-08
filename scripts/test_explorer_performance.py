import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "wiki" / "explorer" / "index.html"
LEAFLET_INIT = ROOT / "wiki" / "explorer" / "shared" / "leaflet-init.js"
MANIFEST = ROOT / "wiki" / "explorer" / "shared" / "layer-manifest.json"
PRESETS = ROOT / "wiki" / "explorer" / "shared" / "presets.json"
MAP_DIR = ROOT / "data" / "processed" / "maps"


class ExplorerPerformanceGuardrails(unittest.TestCase):
    def test_layer_control_does_not_preload_all_overlays(self) -> None:
        html = INDEX_HTML.read_text(encoding="utf-8")
        match = re.search(r"async function buildLayerControl\(\) \{(?P<body>.*?)\n      \}", html, re.S)
        self.assertIsNotNone(match, "buildLayerControl() not found")
        body = match.group("body")
        self.assertNotIn("await lm.preload(key)", body)
        self.assertIn("overlayPlaceholders", body)

    def test_json_cache_buster_is_stable(self) -> None:
        html = INDEX_HTML.read_text(encoding="utf-8")
        leaflet = LEAFLET_INIT.read_text(encoding="utf-8")
        self.assertIn('meta name="np-build"', html)
        self.assertNotIn("return String(Date.now())", leaflet)

    @unittest.skipUnless(shutil.which("node"), "Node.js missing")
    def test_hydropower_map_labels_separate_current_and_legacy_capacity(self) -> None:
        script = """
const fs=require('fs'), vm=require('vm'), assert=require('assert');
const context={window:{}};
vm.runInNewContext(fs.readFileSync('wiki/explorer/shared/leaflet-init.js','utf8'),context);
const map=JSON.parse(fs.readFileSync('data/processed/maps/hydropower_project_display_points.geojson'));
const jagdulla=map.features.find(f=>f.properties.project==='Jagdulla HEP').properties;
const manifest=JSON.parse(fs.readFileSync('wiki/explorer/shared/layer-manifest.json'));
const api=context.window.NepalExplorer;
for(const [key,def] of Object.entries(manifest.layers)) {
  if(!def.path.includes('hydropower_project_display_points')) continue;
  assert.strictEqual(def.style.radius_field,'capacity_mw',key);
  for(const html of [api.tooltipHTML(jagdulla,def.tooltip_fields),api.popupHTML(jagdulla,def.popup_fields)]) {
    assert(html.includes('106 MW (current DoED)'),key);
    assert(html.includes('307 MW (legacy Naxa)'),key);
  }
  const normal=api.tooltipHTML({project:'Test',capacity_mw:42},def.tooltip_fields);
  assert(normal.includes('42 MW'),key);
  assert(!normal.includes('legacy'),key);
}
"""
        result=subprocess.run(["node","-e",script],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)

    def test_shared_geojson_sources_are_cached_by_path(self) -> None:
        leaflet = LEAFLET_INIT.read_text(encoding="utf-8")
        self.assertIn("this.sourceCache", leaflet)
        self.assertIn("this.sourceCache[path] = loadJSON(path)", leaflet)

    def test_default_startup_map_payload_budget(self) -> None:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        presets = json.loads(PRESETS.read_text(encoding="utf-8"))
        default = presets["presets"][presets["default_preset"]]
        startup_layers = set(default.get("layers_on", [])) | {"country_outline"}
        total = 0
        for key in startup_layers:
            rel = manifest["layers"][key]["path"]
            total += (MAP_DIR / Path(rel).name).stat().st_size
        self.assertLess(total, 2_200_000)

    def test_energy_infrastructure_layers_are_opt_in(self) -> None:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        presets = json.loads(PRESETS.read_text(encoding="utf-8"))
        new_layers = ["grid_substations", "industrial_load_anchors", "fossil_pipeline", "fossil_depots",
                      "non_dam_storage", "doed_nonhydro_operating", "clean_industry_siting"]
        overview_on = set(presets["presets"]["overview"]["layers_on"])
        energy = presets["presets"]["energy_infrastructure"]
        for key in new_layers:
            layer = manifest["layers"][key]
            for field in ["path", "kind", "label", "style", "roleByPreset"]:
                self.assertIn(field, layer, key)
            self.assertTrue((MAP_DIR / Path(layer["path"]).name).exists(), key)
            self.assertEqual(layer["roleByPreset"].get("overview", "off"), "off", key)
            self.assertNotIn(key, overview_on, key)
            self.assertNotEqual(layer["roleByPreset"].get("energy_infrastructure", "off"), "off", key)
        for key in energy["layers_on"]:
            self.assertIn(key, manifest["layers"], key)
            self.assertNotEqual(manifest["layers"][key]["roleByPreset"].get("energy_infrastructure", "off"), "off", key)
        self.assertIn("grid_substations", energy["layers_on"])
        self.assertIn("reference midpoint", manifest["layers"]["doed_nonhydro_operating"]["label"])
        self.assertIn("schematic", manifest["layers"]["fossil_pipeline"]["label"])

    def test_energy_infrastructure_preset_payload_budget(self) -> None:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        presets = json.loads(PRESETS.read_text(encoding="utf-8"))
        paths = {manifest["layers"][key]["path"] for key in presets["presets"]["energy_infrastructure"]["layers_on"]}
        total = sum((MAP_DIR / Path(rel).name).stat().st_size for rel in paths)
        self.assertLess(total, 4_000_000)

    def test_country_outline_is_simplified_for_startup(self) -> None:
        self.assertLess((MAP_DIR / "nepal_country_outline.geojson").stat().st_size, 250_000)

    def test_semantic_index_is_query_triggered_not_idle_preloaded(self) -> None:
        html = INDEX_HTML.read_text(encoding="utf-8")
        self.assertNotIn("requestIdleCallback(loadVectorBoost", html)
        self.assertNotIn("scheduleVectorBoost", html)
        self.assertIn("if (useMeaningBoost && !vectorBoost && requestVectorBoost)", html)

    def test_search_result_dom_starts_bounded(self) -> None:
        html = INDEX_HTML.read_text(encoding="utf-8")
        self.assertIn('let searchVisibleLimit = 9;', html)
        self.assertIn('const visible = filtered.slice(0, searchVisibleLimit);', html)


if __name__ == "__main__":
    unittest.main()
