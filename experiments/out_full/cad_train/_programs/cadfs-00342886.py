import sand3d as s3d

OVERALL_LENGTH = 127.0
BASE_HEIGHT = 31.75
RAISED_HEIGHT = 63.5
BASE_DEPTH = 38.1
RAISED_DEPTH = 19.05

base = s3d.box("Base", OVERALL_LENGTH, BASE_DEPTH, BASE_HEIGHT)
raised_plane = s3d.Frame((0, -BASE_DEPTH / 2, BASE_HEIGHT), normal=(0, 1, 0), up=(0, 0, 1))
left = s3d.extrude("LeftRaisedSection", s3d.poly([(OVERALL_LENGTH / 2, 0), (OVERALL_LENGTH / 2, RAISED_HEIGHT - BASE_HEIGHT), (0, 0)]), RAISED_DEPTH, on=raised_plane)
right = s3d.extrude("RightRaisedSection", s3d.poly([(0, 0), (-OVERALL_LENGTH / 2, 0), (0, RAISED_HEIGHT - BASE_HEIGHT)]), RAISED_DEPTH, on=raised_plane)
s3d.join(base, left, right)