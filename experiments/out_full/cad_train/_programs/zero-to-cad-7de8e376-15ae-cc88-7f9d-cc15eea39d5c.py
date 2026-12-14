import sand3d as s3d
OUTER_DIA = 40.0
LENGTH = 80.0
WALL_THK = 5.0
INNER_DIA = OUTER_DIA - 2 * WALL_THK
FLANGE_DIA = 60.0
FLANGE_THK = 8.0
KEY_WIDTH = 8.0
KEY_DEPTH = WALL_THK
KEY_LENGTH = 60.0
HOLE_DIA = 5.0
HOLE_SPACING = 20.0
CHAMFER_DIST = 1.0
body = s3d.tube("body", OUTER_DIA, INNER_DIA, LENGTH)
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIA, FLANGE_THK), z=LENGTH)
s3d.join(body, flange)
holes = s3d.at(s3d.cylinder("mounting holes", HOLE_DIA, FLANGE_THK + 2 * WALL_THK), on=s3d.grid(2, 1, HOLE_SPACING), z=LENGTH - WALL_THK)
s3d.cut(body, holes)
keyway = s3d.at(s3d.box("keyway", KEY_DEPTH, KEY_WIDTH, KEY_LENGTH), x=INNER_DIA / 2 + KEY_DEPTH / 2, z=(LENGTH - KEY_LENGTH) / 2)
s3d.cut(body, keyway)
s3d.chamfer(body, CHAMFER_DIST, edges="keyway.side")