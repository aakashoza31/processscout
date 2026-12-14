import sand3d as s3d

HEIGHT = 16.62
TOP_LEFT_X = -13.5
LOWER_LEFT_X = -10.2
SLOPE_END_HEIGHT = 8.96
OFFSET = 25.0
DEPTH = 10.0

part = s3d.extrude("ExtrudedProfile", [(6.75, 0.0), (6.75, HEIGHT), (TOP_LEFT_X + 6.75, HEIGHT), (LOWER_LEFT_X + 6.75, SLOPE_END_HEIGHT), (LOWER_LEFT_X + 6.75, 0.0)], DEPTH)
s3d.at(part, x=0, y=OFFSET + DEPTH / 2, z=0, rx=90)