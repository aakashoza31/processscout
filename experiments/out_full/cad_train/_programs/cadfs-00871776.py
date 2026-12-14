import sand3d as s3d

FLANGE_WIDTH = 160
FLANGE_THICKNESS = 9
WEB_THICKNESS = 6
WEB_HEIGHT = 104
ROOT_RADIUS = 15
EXTRUSION_DEPTH = 400

X_OUTER = 80
X_ROOT = 18
X_WEB = 3
Y_BOTTOM = -76
Y_BOTTOM_INNER = -67
Y_WEB_BOTTOM = -52
Y_WEB_TOP = 52
Y_TOP_INNER = 67
Y_TOP = 76

section = s3d.poly([
    (-X_OUTER, Y_BOTTOM), (X_OUTER, Y_BOTTOM),
    (X_OUTER, Y_BOTTOM_INNER), (X_ROOT, Y_BOTTOM_INNER),
    s3d.arc(center=(X_ROOT, Y_WEB_BOTTOM), r=ROOT_RADIUS, start=270, end=180),
    (X_WEB, Y_WEB_TOP),
    s3d.arc(center=(X_ROOT, Y_WEB_TOP), r=ROOT_RADIUS, start=180, end=90),
    (X_OUTER, Y_TOP_INNER), (X_OUTER, Y_TOP),
    (-X_OUTER, Y_TOP), (-X_OUTER, Y_TOP_INNER), (-X_ROOT, Y_TOP_INNER),
    s3d.arc(center=(-X_ROOT, Y_WEB_TOP), r=ROOT_RADIUS, start=90, end=0),
    (-X_WEB, Y_WEB_BOTTOM),
    s3d.arc(center=(-X_ROOT, Y_WEB_BOTTOM), r=ROOT_RADIUS, start=180, end=270),
    (-X_OUTER, Y_BOTTOM_INNER)
])
s3d.extrude("Extruded_Profile", section, EXTRUSION_DEPTH)