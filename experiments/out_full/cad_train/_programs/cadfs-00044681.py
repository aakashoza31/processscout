import sand3d as s3d

X_LEFT = -35.25
X_RIGHT = 27.74
X_STEP = 22.66
Y_BOTTOM = -15.6
Y_SHELF = -10.52
Y_TOP = 4.08
EXTRUSION_DEPTH = 19.685
HOLE_DIAMETER = 3.175
HOLE_Y = -4.17

profile = s3d.poly([(X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_TOP), (X_STEP, Y_TOP), (X_STEP, Y_SHELF), (X_LEFT, Y_SHELF)])
part = s3d.extrude("Part", profile, EXTRUSION_DEPTH, both=True)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((X_STEP, HOLE_Y, 0), (1, 0, 0), (0, 0, 1)))
s3d.transform(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2, z=EXTRUSION_DEPTH / 2)