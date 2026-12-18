"""Parking core: hourly vs daily cap, height filter, value score."""
def _clamp(x,lo=0.0,hi=100.0): return max(lo,min(hi,x))
def analyze(payload):
    hours=float(payload.get("hours",5)); height=float(payload.get("vehicle_height_m",1.9))
    items=[]; warnings=[]; eligible=[]
    for o in payload.get("options",[]):
        cost=min(float(o["hourly"])*hours,float(o["daily_cap"]))
        walk=float(o["walk_min"]); free=int(o["free_spots"])
        if free<=0:
            verdict="full"; score=0.0; warnings.append("full_option")
        elif float(o["height_m"])<height:
            verdict="low"; score=0.0; warnings.append("height_limit")
        else:
            score=round(_clamp(100-cost*1.1-walk*2.2+(6 if o.get("covered") else 0)+(4 if o.get("ev") else 0)),1)
            verdict="good" if score>=55 else "pricey"
            eligible.append((score,cost,walk,str(o["name"]),float(o["hourly"])*hours>float(o["daily_cap"])))
        items.append({"name":str(o["name"]),"score":score,"verdict":verdict,"metric":round(cost,2),
          "detail":f"cost {cost:.2f} · walk {walk:.0f} min · {free} free · max {float(o['height_m']):.1f} m"
                   +(" · covered" if o.get("covered") else "")+(" · EV" if o.get("ev") else "")})
    best=max(eligible)[3] if eligible else "—"
    cheapest=min((e[1] for e in eligible),default=0)
    best_walk=max(eligible)[2] if eligible else 0
    if eligible and max(eligible)[4]: warnings.append("cap_saves")
    return {"best":best,"primary":f"{cheapest:.2f}","secondary":f"{best_walk:.0f} min","items":items,
            "warnings":sorted(set(warnings))}

AGENT="ara1878"; PORT=18780; NAME="Parking Planner"; ACCENT="#60a5fa"
METRIC_LABEL="Cost for the stay"
DEMO='{"hours": 5, "vehicle_height_m": 1.9, "options": [{"name": "Central Garage", "hourly": 6, "daily_cap": 38, "walk_min": 4, "covered": true, "ev": true, "free_spots": 42, "height_m": 2.1}, {"name": "Riverside Lot", "hourly": 3.5, "daily_cap": 22, "walk_min": 11, "covered": false, "ev": false, "free_spots": 18, "height_m": 3.5}, {"name": "Station Park", "hourly": 5, "daily_cap": 30, "walk_min": 6, "covered": true, "ev": true, "free_spots": 7, "height_m": 2.0}, {"name": "Old Town Bays", "hourly": 4.2, "daily_cap": 26, "walk_min": 8, "covered": false, "ev": false, "free_spots": 0, "height_m": 2.6}, {"name": "Mall Deck", "hourly": 7, "daily_cap": 45, "walk_min": 3, "covered": true, "ev": true, "free_spots": 65, "height_m": 2.2}]}'
import json as _json
def demo_payload(): return _json.loads(DEMO)
def demo_result(): return analyze(demo_payload())
def demo_text():
    r=demo_result(); lines=[f"ARA 1878 — Parking Planner (demo, 2026-12-18)"]
    for i in r["items"]:
        lines.append(f"- {i['name']:<22} score {i['score']:>5}  {i['verdict']:<9} {i['detail']}")
    lines.append(f"Best: {r['best']} · {r['primary']} · {r['secondary']} · warnings: {', '.join(r['warnings']) or 'none'}")
    return "\n".join(lines)+"\n"
def grafico_svg():
    r=demo_result(); items=r["items"]; mx=max((i["metric"] for i in items),default=1) or 1
    h=90+len(items)*46; out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" font-family="sans-serif">',
      f'<rect width="760" height="{h}" fill="#0b1020"/>',
      f'<text x="28" y="40" fill="#eef2ff" font-size="22" font-weight="700">ARA 1878 — {METRIC_LABEL}</text>']
    for k,i in enumerate(items):
        y=64+k*46; wdt=max(4,430*i["metric"]/mx)
        out.append(f'<text x="28" y="{y+20}" fill="#aab6d3" font-size="15">{i["name"]}</text>')
        out.append(f'<rect x="240" y="{y}" width="{wdt:.1f}" height="26" rx="13" fill="{ACCENT}"/>')
        out.append(f'<text x="{250+wdt:.1f}" y="{y+20}" fill="#eef2ff" font-size="15">{i["metric"]:.1f}</text>')
    out.append("</svg>"); return "\n".join(out)+"\n"
