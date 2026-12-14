import sand3d as s3d

X_LEFT = -22.78
X_RIGHT = 19.66
Y_BOTTOM = 7.44
Y_ARC = 0.441
CORNER_RADIUS = 5.0
Y_TOP = -4.56
OFFSET_DISTANCE = 25.0
THICKNESS = 2.0

plate = s3d.extrude("ParametricSolid", s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_ARC),
    s3d.arc(center=(X_RIGHT - CORNER_RADIUS, Y_ARC), r=CORNER_RADIUS, start=0, end=-90),
    (X_LEFT + CORNER_RADIUS, Y_TOP),
    s3d.arc(center=(X_LEFT + CORNER_RADIUS, Y_ARC), r=CORNER_RADIUS, start=-90, end=-180),
]), THICKNESS)
s3d.at(plate, x=(X_LEFT + X_RIGHT) / 2, y=(Y_BOTTOM + Y_TOP) / 2, z=0)