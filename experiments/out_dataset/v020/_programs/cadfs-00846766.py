import sand3d as s3d

X_LEFT = -40.34
X_RIGHT = -5.34
X_UPRIGHT_RIGHT = -31.59
Y_BOTTOM = -1.85
Y_BASE_TOP = 3.15
Y_TOP = 28.15
DEPTH = 25.0
HOLE_DIAMETER = 3.0

x_center = (X_LEFT + X_RIGHT) / 2
part = s3d.extrude("L_bracket", s3d.poly([
    (X_LEFT - x_center, Y_BOTTOM),
    (X_LEFT - x_center, Y_TOP),
    (X_UPRIGHT_RIGHT - x_center, Y_TOP),
    (X_UPRIGHT_RIGHT - x_center, Y_BASE_TOP),
    (X_RIGHT - x_center, Y_BASE_TOP),
    (X_RIGHT - x_center, Y_BOTTOM),
]), DEPTH)
part = s3d.at(part, y=-(Y_BOTTOM + Y_TOP) / 2)
# Source sketch hole centres (x, depth coordinate), rounded to the sketch's hundredth-millimetre precision.
HOLE_CENTRES = [(-24.15, -17.81), (-24.10, -6.78), (-12.39, -12.37)]
s3d.hole(part, HOLE_DIAMETER, on=[
    s3d.Frame((x - x_center, (Y_BASE_TOP + Y_BOTTOM) / 2 - (Y_BOTTOM + Y_TOP) / 2, -z), normal=(0, 1, 0), up=(0, 0, 1))
    for x, z in HOLE_CENTRES
])