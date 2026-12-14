import sand3d as s3d

X_LEFT = -80.64
X_RIGHT = 81.92
PLATE_WIDTH = X_RIGHT - X_LEFT
THICKNESS = 8.89
PLATE_LENGTH = 83.82
LEFT_ARC_END = 10.4775
RIGHT_ARC_START = 74.81

section = s3d.poly([
    s3d.spline([(0, THICKNESS), (3.18, 2.02), (LEFT_ARC_END, 0)]),
    (RIGHT_ARC_START, 0),
    s3d.spline([(RIGHT_ARC_START, 0), (81.17, 2.56), (PLATE_LENGTH, THICKNESS)]),
    (0, THICKNESS),
])
plate = s3d.extrude("ParametricPlate", section, PLATE_WIDTH)
s3d.at(plate, ry=90, x=-PLATE_WIDTH / 2)