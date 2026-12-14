import sand3d as s3d

WIDTH = 120.0
DEPTH = 25.0
THICKNESS = 4.0
LEFT = -16.89
RIGHT = 103.11
BOTTOM = -4.8
TOP = 20.2
Z_BASE = 25.0
HOLE_D = 6.0
HOLE_X = 10.27

plate = s3d.extrude("ParametricPlate", s3d.poly([
    (LEFT, BOTTOM),
    (88.81, BOTTOM),
    s3d.arc(center=(89.710, 7.78), r=13.05, start=-3.0, end=87.0),
    (LEFT, TOP),
]), THICKNESS)
s3d.hole(plate, HOLE_D, on=(HOLE_X, 0))
s3d.at(plate, z=Z_BASE)
s3d.transform(plate, x=-(LEFT + RIGHT) / 2, y=-(BOTTOM + TOP) / 2, z=-Z_BASE)