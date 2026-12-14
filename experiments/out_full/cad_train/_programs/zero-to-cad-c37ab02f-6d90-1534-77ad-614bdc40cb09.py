import sand3d as s3d

WIDTH = 70.0
DEPTH = 12.0
HEIGHT = 6.0
WEB_THICKNESS = 2.0
CHAMFER = 0.5
HOLE_DIAMETER = 4.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 6.0

part = s3d.box("Part", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(part, CHAMFER, edges="side")
s3d.hole(part, HOLE_DIAMETER)
notch = s3d.box("notch tool", NOTCH_WIDTH + CHAMFER, NOTCH_DEPTH, HEIGHT / 2.0)
notch = s3d.at(notch, x=WIDTH / 2.0 - NOTCH_WIDTH / 2.0 + CHAMFER / 2.0, z=HEIGHT / 2.0)
other_notch = s3d.transform(s3d.copy(notch), mirror="x")
s3d.cut(part, notch, other_notch)