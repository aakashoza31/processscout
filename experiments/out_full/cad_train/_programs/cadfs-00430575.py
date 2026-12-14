import sand3d as s3d

X_LEFT = -5.0
X_TOP_RIGHT = 5.0
X_RIGHT = 13.0
Y_BOTTOM = 6.0
Y_TOP = 24.0
Y_SLOPE_END = 22.44
EXTRUSION_DEPTH = 20.0
HOLE_RADIUS = 1.5

body = s3d.extrude("Body", s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_LEFT, Y_TOP),
    (X_TOP_RIGHT, Y_TOP),
    (X_RIGHT, Y_SLOPE_END),
    (X_RIGHT, Y_BOTTOM),
]), EXTRUSION_DEPTH, both=True)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(0.0, 19.0), (8.0, 11.0)])
s3d.at(body, y=-(Y_BOTTOM + Y_TOP) / 2, z=EXTRUSION_DEPTH / 2)