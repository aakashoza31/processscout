import sand3d as s3d
BODY_LENGTH = 257.0
BODY_WIDTH = 24.0
BODY_DEPTH = 28.0
SHOULDER_X = 6.0
LOWER_X = 18.0
SLANT_HEIGHT = 12.0
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 24.0
POCKET_DEPTH = 18.0
HOLE_DIAMETER = 5.0
COUNTERBORE_DIAMETER = 10.0
HOLE_DEPTH = 11.0
body = s3d.extrude("Body", s3d.poly([(6, 14), (12, 8), (12, -14), (-6, -14), (-12, -2), (-12, 14)]), BODY_LENGTH)
pocket_a = s3d.at(s3d.box("Pocket A", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=3.0, y=3.0, z=43.0)
pocket_b = s3d.at(s3d.box("Pocket B", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=3.0, y=3.0, z=165.0)
s3d.cut(body, pocket_a, pocket_b)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((-6, 3, 43), normal=(1, 0, 0)), cbore=(COUNTERBORE_DIAMETER, HOLE_DEPTH))
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((-6, 3, 165), normal=(1, 0, 0)), cbore=(COUNTERBORE_DIAMETER, HOLE_DEPTH))