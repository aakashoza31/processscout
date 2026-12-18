"""A single self-contained HTML report: the text report per part plus a 3D view (inline WebGL, no
internet needed) where clicking a problem paints the faces it covers in red."""
from __future__ import annotations

import base64
import html
import json

import numpy as np

from . import __version__

ROUTE = {"conventional_as_is": "Makeable as-is", "after_edits": "Makeable after design edits",
         "am_only": "3D printing only", "am_now": "Printable now; conventional needs edits", "no_route": "No route found", "check_units": "Check units",
         "out_of_scope": "Out of scope"}
TONE = {"conventional_as_is": "ok", "after_edits": "warn", "am_only": "warn", "am_now": "warn", "no_route": "bad",
        "check_units": "warn", "out_of_scope": "bad"}


def _label(p):
    from .cli import _label as lab
    return lab(p) if p else "-"


def viz_data(mesh, assessments):
    """Mesh (float32 vertices, uint32 faces) and, per process, per violation, the faces it covers."""
    v = np.asarray(mesh.vertices, dtype=np.float32)
    f = np.asarray(mesh.faces, dtype=np.uint32)
    flags = {}
    for a in assessments:
        flags[a.process] = []
        for vi in a.violations:
            fc = vi.faces
            if fc is None or len(fc) == 0:
                flags[a.process].append(None)
                continue
            fc = np.asarray(fc).reshape(-1)
            fc = np.unique(fc[(fc >= 0) & (fc < len(f))]).astype(np.uint32)
            flags[a.process].append(fc)
    return dict(v=v, f=f, flags=flags)


def _b64(a):
    return base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()


def _esc(x):
    return html.escape(str(x))


def _part_html(i, p, viz, top):
    b = p["measures"]["bbox"]
    mat = p.get("grade_label") or p["material"] or "not declared (all material families allowed)"
    mass = f" · {p['mass_kg'] * 1000:.0f} g" if p.get("mass_kg") else ""
    out = [f'<section class="part"><h2>{_esc(p["name"])}</h2>',
           f'<p class="meta">{b[0]:.1f} × {b[1]:.1f} × {b[2]:.1f} mm{mass} · material: {_esc(mat)}</p>',
           f'<p class="verdict {TONE.get(p["route"], "warn")}">{ROUTE.get(p["route"], p["route"])}</p>',
           '<div class="grid"><div class="left">']
    if p.get("by_material"):
        out.append("<h3>If made in</h3><table><tr><th>Material</th><th>Best process</th><th>Verdict</th><th>Mass</th></tr>")
        for x in p["by_material"].values():
            out.append(f"<tr><td>{_esc(x['label'])}</td><td>{_label(x['top']) if x['top'] else 'no route'}</td>"
                       f"<td>{ROUTE.get(x['route'], x['route'])}</td><td>{x['mass_kg'] * 1000:.0f} g</td></tr>")
        out.append("</table>")
    out.append("<h3>Processes</h3><table><tr><th>#</th><th>Process</th><th>State</th><th>Fit</th>"
               "<th>Tolerance (typ / best)</th><th>Cost per part</th></tr>")
    for k, x in enumerate(p["ranking"][:top], 1):
        state = "feasible" if x["feasible"] else ("after edits" if x["after_edits"] else "not feasible")
        cap = (p.get("capability") or {}).get(x["process"])
        tol = f"±{cap['tol_typical']:.3g} / ±{cap['tol_best']:.3g} mm" if cap else "-"
        est = (p.get("cost") or {}).get(x["process"])
        c = (f"~${est['unit']:,.2f} at {est['qty']} <span class='dim'>(one-time ${est['fixed']:,.0f})</span>"
             if est else "-")
        out.append(f"<tr><td>{k}</td><td>{_label(x['process'])}</td><td>{state}</td><td>{x['fit']:.2f}</td>"
                   f"<td>{tol}</td><td>{c}</td></tr>")
    out.append("</table><h3>Problems <span class='dim'>(click one to show it on the part)</span></h3><ul class='probs'>")
    shown = [x["process"] for x in p["ranking"][:top]]
    edits = [x["process"] for x in p["ranking"] if not x["feasible"] and x["after_edits"] and x["process"] not in shown][:top]
    n = 0
    for proc in shown + edits:
        for j, v in enumerate(p["assessments"][proc]["violations"]):
            has = viz is not None and viz["flags"].get(proc) and j < len(viz["flags"][proc]) and viz["flags"][proc][j] is not None
            where = ""
            for t in v["trace"][:1]:
                if "brep_face" in t:
                    where = f" → CAD face #{t['brep_face']} ({_esc(t.get('surface', ''))})"
                elif t.get("call", -1) >= 0:
                    where = f" → line {t['line']}: <code>{_esc(t['code'][:80])}</code>"
            attr = f' data-p="{i}" data-k="{_esc(proc)}:{j}"' if has else ""
            out.append(f"<li class='{v['severity']}{' click' if has else ''}'{attr}><b>{_label(proc)}</b> · "
                       f"{v['severity']}: {_esc(v['message'])}{where}</li>")
            n += 1
    if n == 0:
        out.append("<li class='none'>No problems found for these processes.</li>")
    out.append("</ul></div>")
    if viz is not None:
        out.append(f'<div class="right"><canvas id="c{i}" width="520" height="420"></canvas>'
                   '<p class="dim">Drag to rotate, wheel to zoom. Red = faces of the selected problem.</p></div>')
    out.append("</div></section>")
    return "\n".join(out)


JS = r"""
function b64(s, T){const b=atob(s), u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new T(u.buffer);}
function viewer(i, d){
  const cv=document.getElementById('c'+i); const gl=cv.getContext('webgl2'); if(!gl){cv.replaceWith('WebGL2 not available');return null;}
  const V=b64(d.v,Float32Array), F=b64(d.f,Uint32Array), nF=F.length/3;
  let lo=[1e30,1e30,1e30], hi=[-1e30,-1e30,-1e30];
  for(let k=0;k<V.length;k+=3)for(let a=0;a<3;a++){lo[a]=Math.min(lo[a],V[k+a]);hi[a]=Math.max(hi[a],V[k+a]);}
  const c=[0,1,2].map(a=>(lo[a]+hi[a])/2), R=Math.max(1e-9,Math.hypot(hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2])/2);
  const P=new Float32Array(nF*9), C=new Float32Array(nF*9);
  for(let t=0;t<nF;t++)for(let s=0;s<3;s++){const v=F[3*t+s];for(let a=0;a<3;a++)P[9*t+3*s+a]=(V[3*v+a]-c[a])/R;}
  const vs=`#version 300 es
  in vec3 p; in vec3 col; uniform mat4 M; out vec3 vp; out vec3 vc;
  void main(){vec4 q=M*vec4(p,1.0); vp=q.xyz; vc=col; gl_Position=vec4(q.x, q.y, -q.z*0.5, 1.0);}`;
  const fs=`#version 300 es
  precision highp float; in vec3 vp; in vec3 vc; out vec4 o;
  void main(){vec3 n=normalize(cross(dFdx(vp),dFdy(vp))); float l=0.35+0.65*abs(n.z); o=vec4(vc*l,1.0);}`;
  function sh(t,s){const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x;}
  const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);gl.useProgram(pr);
  function buf(a,name){const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,a,gl.DYNAMIC_DRAW);
    const l=gl.getAttribLocation(pr,name);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,3,gl.FLOAT,false,0,0);return b;}
  buf(P,'p'); const cb=buf(C,'col');
  gl.enable(gl.DEPTH_TEST); let rx=-0.6, ry=0.7, z=0.85;
  function paint(faces){for(let t=0;t<nF;t++)for(let s=0;s<3;s++){C[9*t+3*s]=0.72;C[9*t+3*s+1]=0.74;C[9*t+3*s+2]=0.78;}
    if(faces){const G=b64(faces,Uint32Array);for(const t of G)for(let s=0;s<3;s++){C[9*t+3*s]=0.86;C[9*t+3*s+1]=0.16;C[9*t+3*s+2]=0.13;}}
    gl.bindBuffer(gl.ARRAY_BUFFER,cb);gl.bufferData(gl.ARRAY_BUFFER,C,gl.DYNAMIC_DRAW);draw();}
  function draw(){const cx=Math.cos(rx),sx=Math.sin(rx),cy=Math.cos(ry),sy=Math.sin(ry);
    const r=[[cy,0,sy],[sx*sy,cx,-sx*cy],[-cx*sy,sx,cx*cy]], k=z/(cv.width/cv.height);
    const M=new Float32Array([r[0][0]*k,r[1][0]*z,r[2][0],0, r[0][1]*k,r[1][1]*z,r[2][1],0, r[0][2]*k,r[1][2]*z,r[2][2],0, 0,0,0,1]);
    gl.uniformMatrix4fv(gl.getUniformLocation(pr,'M'),false,M);
    gl.viewport(0,0,cv.width,cv.height);gl.clearColor(0.98,0.98,0.99,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.drawArrays(gl.TRIANGLES,0,nF*3);}
  let drag=null; cv.onmousedown=e=>drag=[e.clientX,e.clientY]; window.addEventListener('mouseup',()=>drag=null);
  cv.onmousemove=e=>{if(!drag)return;ry+=(e.clientX-drag[0])*0.01;rx+=(e.clientY-drag[1])*0.01;drag=[e.clientX,e.clientY];draw();};
  cv.onwheel=e=>{e.preventDefault();z*=Math.exp(-e.deltaY*0.001);draw();};
  paint(null); return paint;
}
const painters={};
for(const [i,d] of Object.entries(DATA)) painters[i]=viewer(i,d);
document.querySelectorAll('li.click').forEach(li=>li.onclick=()=>{
  const i=li.dataset.p, [proc,j]=li.dataset.k.split(':');
  document.querySelectorAll(`li.click[data-p="${i}"]`).forEach(x=>x.classList.remove('sel'));
  li.classList.add('sel'); if(painters[i]) painters[i](DATA[i].flags[proc][+j]);
});
"""

CSS = """
body{font:14px/1.45 -apple-system,Segoe UI,Roboto,sans-serif;color:#1d2330;margin:0;background:#f4f5f7}
header{background:#1d2330;color:#fff;padding:18px 28px}header h1{margin:0;font-size:20px}header p{margin:4px 0 0;color:#b9c0cc}
main{max-width:1180px;margin:0 auto;padding:18px}
.part{background:#fff;border:1px solid #e1e4ea;border-radius:10px;padding:18px 22px;margin-bottom:18px}
h2{margin:0 0 4px;font-size:18px}h3{font-size:14px;margin:16px 0 6px}
.meta,.dim{color:#6b7385}.verdict{display:inline-block;padding:3px 10px;border-radius:12px;font-weight:600}
.ok{background:#e3f4e8;color:#1c6b36}.warn{background:#fdf1dc;color:#8a5a00}.bad{background:#fbe3e1;color:#9b1c13}
.grid{display:flex;gap:22px;flex-wrap:wrap}.left{flex:1 1 560px;min-width:0}.right{flex:0 0 520px}
table{border-collapse:collapse;width:100%;font-size:13px}td,th{border-bottom:1px solid #eceef2;padding:5px 6px;text-align:left}
th{color:#6b7385;font-weight:600}canvas{border:1px solid #e1e4ea;border-radius:8px;cursor:grab;max-width:100%}
ul.probs{list-style:none;padding:0;margin:0}ul.probs li{padding:6px 8px;border-radius:6px;margin:3px 0;background:#f7f8fa}
li.hard{border-left:3px solid #c2362b}li.soft{border-left:3px solid #d99a20}li.click{cursor:pointer}li.click:hover{background:#eef1f6}
li.sel.click{background:#fde8e6}code{font-size:12px;background:#eef0f4;padding:1px 4px;border-radius:4px}
footer{color:#6b7385;font-size:12px;text-align:center;padding:12px 0 28px}
"""


def render(report: dict, viz: dict | None, top: int = 3) -> str:
    """The whole report as one HTML string. `viz` maps part index -> viz_data(...)."""
    viz = viz or {}
    title = f"ProcessScout report — {report['program']}"
    body = []
    if report["error"]:
        body.append(f"<section class='part'><p class='verdict bad'>Failed to build</p><p>{_esc(report['error'])}</p></section>")
    for n in (report.get("notes") or {}).get("simplified", []):
        body.append(f"<p class='dim'>Note: large mesh simplified from {n['from_tris']:,} to {n['to_tris']:,} "
                    "triangles before measuring; the thinnest walls may be slightly off.</p>")
    for i, p in enumerate(report["parts"]):
        body.append(_part_html(i, p, viz.get(i), top))
    data = {str(i): dict(v=_b64(d["v"]), f=_b64(d["f"]),
                         flags={k: [(_b64(x) if x is not None else None) for x in vs] for k, vs in d["flags"].items()})
            for i, d in viz.items()}
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{_esc(title)}</title><style>{CSS}</style></head>
<body><header><h1>ProcessScout report</h1><p>{_esc(report['program'])} · {report['n_parts']} part(s) · ProcessScout {__version__}</p></header>
<main>{''.join(body)}</main>
<footer>A verdict means no blocking problem was found under the implemented rules (design-guide rules of thumb). It is not a quote and not a substitute for a manufacturing engineer's review.
Costs are indicative. See the README for what is and is not validated.</footer>
<script>const DATA={json.dumps(data)};{JS}</script></body></html>"""
