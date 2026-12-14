import sand3d as s3d

WIDTH = 76.2
HEIGHT = 25.4
LENGTH = 76.2
NOTCH_HEIGHT = 7.09
NOTCH_X0 = 12.7
NOTCH_X1 = 25.4
CUT_WIDTH = 25.4
CUT_DEPTH = 25.4
CUT_HEIGHT = 25.4
CUT_X0 = -38.1
CUT_X1 = -12.7
HOLE_RADIUS = 9.525
HOLE_X = -12.7
HOLE_Z = 12.7

body = s3d.extrude("MainSolid", s3d.poly([
    (-38.1, -12.7), (38.1, -12.7), (38.1, 12.7),
    (25.4, 12.7), (25.4, 7.09),
    (12.7, 7.09), (12.7, 12.7), (-38.1, 12.7),
]), LENGTH)
recess = s3d.at(s3d.box("RecessTool", CUT_WIDTH, CUT_DEPTH, CUT_HEIGHT), x=-25.4, y=0, z=12.7)
s3d.cut(body, recess)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.Frame((HOLE_X, 12.7, HOLE_Z), normal=(0, 1, 0), up=(0, 0, 1)))