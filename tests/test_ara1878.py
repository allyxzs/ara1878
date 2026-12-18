import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from parking_planner.core import analyze, demo_payload, demo_result, grafico_svg
from parking_planner.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_daily_cap_applied(self):
        p=demo_payload(); p["hours"]=12; r=analyze(p)
        mall=[i for i in r["items"] if i["name"]=="Mall Deck"][0]; self.assertEqual(mall["metric"],45)
    def test_full_and_height_filters(self):
        r=demo_result(); self.assertIn("full_option",r["warnings"])
        p=demo_payload(); p["vehicle_height_m"]=2.4; r2=analyze(p)
        self.assertIn("height_limit",r2["warnings"])
        self.assertEqual([i for i in r2["items"] if i["name"]=="Central Garage"][0]["verdict"],"low")
    def test_best_is_eligible(self):
        r=demo_result(); self.assertNotEqual(r["best"],"Old Town Bays")
    def test_cheaper_with_fewer_hours(self):
        p=demo_payload(); p["hours"]=1
        self.assertLess(float(analyze(p)["primary"]),float(demo_result()["primary"]))
    def test_grafico_deterministic(self): self.assertEqual(grafico_svg(),grafico_svg())
    def test_empty_payload(self): self.assertEqual(analyze({})["best"],"—")
class I18n(unittest.TestCase):
    def keys(self,code):
        m=re.search(code+r":\{([^}]*)\}",PAGE); return set(re.findall(r"(\w+):\"",m.group(1)))
    def test_three_dicts_same_keys(self):
        self.assertEqual(self.keys("en"),self.keys("pt")); self.assertEqual(self.keys("en"),self.keys("es"))
    def test_selector_default_and_storage(self):
        self.assertIn('data-lang="es"',PAGE); self.assertIn("localStorage",PAGE); self.assertIn('||"en"',PAGE)
    def test_readmes_link_each_other(self):
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            with open(os.path.join(ROOT,f),encoding="utf-8") as fh: txt=fh.read()
            for other in ["README.md","README.pt-BR.md","README.es.md"]: self.assertIn(other,txt)
if __name__=="__main__": unittest.main()
