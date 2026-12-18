"""CLI: demo | plan <file> | grafico <file> | serve | --version"""
import json, sys
from .core import analyze, demo_text, grafico_svg, AGENT
from .server import serve
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0]=="demo": print(demo_text(),end=""); return 0
    if argv[0]=="--version": print(f"{AGENT} 1.0.0"); return 0
    if argv[0]=="plan" and len(argv)>1:
        with open(argv[1],encoding="utf-8") as f: payload=json.load(f)
        print(json.dumps(analyze(payload),indent=2,ensure_ascii=False)); return 0
    if argv[0]=="grafico":
        svg=grafico_svg()
        if len(argv)>1:
            with open(argv[1],"w",encoding="utf-8",newline="\n") as f: f.write(svg)
        else: print(svg,end="")
        return 0
    if argv[0]=="serve": serve(); return 0
    print("usage: demo | plan <file.json> | grafico [file.svg] | serve | --version",file=sys.stderr); return 2
