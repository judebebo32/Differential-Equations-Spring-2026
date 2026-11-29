"""Cover for the CHEG 210 book: slope field of y' = -y + sin(t) with solution curves."""
import math, subprocess, sys

W, H = 1600, 560
out_svg, out_png = sys.argv[1], sys.argv[2]
f = lambda t, y: -0.8 * y + 1.6 * math.sin(t)

# plot region (right side)
x0, x1, ty0, ty1 = 640, 1600, -3.2, 3.2
t_min, t_max = 0.0, 12.0
X = lambda t: x0 + (t - t_min) / (t_max - t_min) * (x1 - x0)
Y = lambda y: H / 2 - y / (ty1 - ty0) * H * 0.95

parts = []
# slope field
for i in range(34):
    t = t_min + (i + 0.5) * (t_max - t_min) / 34
    for j in range(15):
        y = ty0 + (j + 0.5) * (ty1 - ty0) / 15
        s = f(t, y)
        dx, dy = 1.0, s
        n = math.hypot(dx * (x1 - x0) / (t_max - t_min), dy * H * 0.95 / (ty1 - ty0))
        L = 9
        ux = dx * (x1 - x0) / (t_max - t_min) / n * L
        uy = -dy * H * 0.95 / (ty1 - ty0) / n * L
        cx, cy = X(t), Y(y)
        parts.append(f'<line x1="{cx-ux:.1f}" y1="{cy-uy:.1f}" x2="{cx+ux:.1f}" y2="{cy+uy:.1f}" stroke="#8fa8d6" stroke-opacity="0.35" stroke-width="2" stroke-linecap="round"/>')
# solution curves (RK4)
colors = ["#f29a3d", "#ffd27a", "#6fd3c7", "#c9a3ff", "#ffffff"]
for k, yi in enumerate([-3.0, -1.5, 0.0, 1.8, 3.0]):
    t, y, h = t_min, yi, 0.02
    pts = []
    while t <= t_max:
        pts.append(f"{X(t):.1f},{Y(y):.1f}")
        k1 = f(t, y); k2 = f(t + h/2, y + h*k1/2); k3 = f(t + h/2, y + h*k2/2); k4 = f(t + h, y + h*k3)
        y += h * (k1 + 2*k2 + 2*k3 + k4) / 6; t += h
    op = 1.0 if k == 2 else 0.75
    w = 4 if k == 2 else 2.5
    parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{colors[k]}" stroke-width="{w}" stroke-opacity="{op}"/>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f1d36"/><stop offset="1" stop-color="#1c3a66"/></linearGradient>
 <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0.38" stop-color="#fff" stop-opacity="0"/><stop offset="0.62" stop-color="#fff" stop-opacity="1"/></linearGradient>
 <mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<g mask="url(#m)">{"".join(parts)}</g>
<rect x="70" y="120" width="70" height="6" fill="#f29a3d"/>
<text x="70" y="168" font-family="Helvetica, Arial, sans-serif" font-size="26" font-weight="700" fill="#f29a3d" letter-spacing="3">CHEG 210 · SPRING 2026</text>
<text x="70" y="250" font-family="Helvetica, Arial, sans-serif" font-size="66" font-weight="700" fill="#ffffff">Applied Mathematics for</text>
<text x="70" y="330" font-family="Helvetica, Arial, sans-serif" font-size="66" font-weight="700" fill="#ffffff">Chemical Engineers</text>
<text x="70" y="400" font-family="Helvetica, Arial, sans-serif" font-size="24" fill="#c8d4ea">Bucknell University · Department of Chemical Engineering · Prof. Jude Okolie</text>
<g transform="translate(1180,470)">
 <rect x="0" y="0" width="360" height="54" rx="8" fill="#0f1d36" fill-opacity="0.85" stroke="#8fa8d6" stroke-opacity="0.4"/>
 <text x="20" y="35" font-family="Georgia, serif" font-style="italic" font-size="24" fill="#ffd27a">dy/dt = −0.8 y + 1.6 sin t</text>
</g>
</svg>'''
open(out_svg, "w").write(svg)
html = out_svg.replace(".svg", ".html")
open(html, "w").write(f'<html><body style="margin:0">{svg}</body></html>')
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                f"--window-size={W},{H}", f"--screenshot={out_png}", f"file://{html}"],
               check=True, capture_output=True)
print("ok", out_png)
