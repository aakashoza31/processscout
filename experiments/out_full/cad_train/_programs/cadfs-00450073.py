import sand3d as s3d

HALF_WIDTH = 228.6
HALF_HEIGHT = 203.2
INNER_X = -25.4
DEPTH = 152.4

profile = s3d.poly([(-HALF_WIDTH, 0), (INNER_X, 0), (INNER_X, -HALF_HEIGHT), (HALF_WIDTH, -HALF_HEIGHT), (HALF_WIDTH, HALF_HEIGHT), (-HALF_WIDTH, HALF_HEIGHT)])
part = s3d.extrude("ExtrudedLProfile", profile, DEPTH)
s3d.at(part, y=HALF_HEIGHT)