import sand3d as s3d

LONG_LEG_LENGTH = 80.0
SHORT_LEG_LENGTH = 40.0
LEG_WIDTH = 20.0
THICKNESS = 10.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 5.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 4.0
HOLE_SPACING_LONG = 30.0
HOLE_SPACING_SHORT = 20.0
HOLE_EDGE_OFFSET = 5.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 15.0

body = s3d.extrude("LBracket", s3d.poly([(-25, -50), (15, -50), (15, -30), (25, -30), (25, 50), (-25, 50)]), THICKNESS)
notch = s3d.extrude("InnerNotch", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), THICKNESS + 1)
notch = s3d.at(notch, x=-5, y=-22.5)
s3d.cut(body, notch)
s3d.fillet(body, FILLET_RADIUS)

s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((-5, 50, THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((15, 50, THICKNESS / 2), normal=(0, 1, 0))], cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((-25, -10, THICKNESS / 2), normal=(-1, 0, 0)), s3d.Frame((-25, 20, THICKNESS / 2), normal=(-1, 0, 0))], cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))