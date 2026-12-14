import sand3d as s3d

OUTER_RADIUS = 30
WALL_THICKNESS = 5
FLANGE_WIDTH = 10
BRACKET_LENGTH = 40
POCKET_DIAMETER = 15
POCKET_DEPTH = 8
HOLE_DIAMETER = 4
HOLE_COUNT = 8
CHAMFER_SIZE = 1

bracket = s3d.transform(s3d.revolve("bracket", [(0, 0), (0, BRACKET_LENGTH), (OUTER_RADIUS, BRACKET_LENGTH), (OUTER_RADIUS + FLANGE_WIDTH, BRACKET_LENGTH / 2), (OUTER_RADIUS, 0)]), rx=-90)
inner = s3d.cylinder("inner", 2 * (OUTER_RADIUS - WALL_THICKNESS), BRACKET_LENGTH)
s3d.cut(bracket, inner)
pocket = s3d.at(s3d.cylinder("pocket", POCKET_DIAMETER, POCKET_DEPTH), y=BRACKET_LENGTH - POCKET_DEPTH)
s3d.cut(bracket, pocket)
holes = s3d.at(s3d.cylinder("hole tool", HOLE_DIAMETER, BRACKET_LENGTH * 1.2), on=s3d.ring(HOLE_COUNT, OUTER_RADIUS + FLANGE_WIDTH / 2))
s3d.cut(bracket, holes)
s3d.chamfer(bracket, CHAMFER_SIZE, angle=1)
