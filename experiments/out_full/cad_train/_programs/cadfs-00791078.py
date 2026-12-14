import sand3d as s3d
LENGTH = 50.8
HEIGHT = 38.1
DEPTH = 31.75
FRONT_OFFSET = 25.4
CUT_DEPTH = 19.05
LEFT_RAMP_WIDTH = 19.05
RIGHT_RAMP_START = 31.75
base = s3d.box("Part", LENGTH, DEPTH, HEIGHT)
cut_y = FRONT_OFFSET + CUT_DEPTH - (FRONT_OFFSET + DEPTH / 2)
left = s3d.extrude("LeftCut", s3d.poly([(-LENGTH / 2, HEIGHT / 2), (-LENGTH / 2, HEIGHT), (-LENGTH / 2 + LEFT_RAMP_WIDTH, HEIGHT)]), CUT_DEPTH)
left = s3d.at(left, rx=90, y=cut_y)
right = s3d.extrude("RightCut", s3d.poly([(-LENGTH / 2 + RIGHT_RAMP_START, HEIGHT), (LENGTH / 2, HEIGHT), (LENGTH / 2, HEIGHT / 2)]), CUT_DEPTH)
right = s3d.at(right, rx=90, y=cut_y)
s3d.cut(base, left, right)