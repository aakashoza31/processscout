import sand3d as s3d

X_LEFT = -39.72
X_RIGHT = -21.76
Y_BOTTOM = 28.2
Y_TOP = 46.16
CORNER_RADIUS = 12.7
EXTRUSION_DEPTH = 910.0058
EXTRUSION_OFFSET = 25.4

WIDTH = X_RIGHT - X_LEFT
HEIGHT = Y_TOP - Y_BOTTOM

profile = s3d.poly([
    (0, -WIDTH / 2),
    (0, WIDTH / 2),
    (-HEIGHT, WIDTH / 2),
    (-HEIGHT, -WIDTH / 2 + CORNER_RADIUS),
    s3d.arc(center=(-HEIGHT + CORNER_RADIUS, -WIDTH / 2 + CORNER_RADIUS), r=CORNER_RADIUS, start=180, end=270),
])
solid = s3d.extrude("ExtrudedSketchSolid", profile, EXTRUSION_DEPTH)
solid = s3d.at(solid, ry=90, x=-EXTRUSION_DEPTH / 2)