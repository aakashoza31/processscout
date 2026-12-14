import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 50.0
BRACKET_THICKNESS = 8.0
RIB_HEIGHT = 12.0
RIB_BASE = 10.0
RIB_COUNT = 5
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0

base = s3d.at(s3d.extrude("WallMountBracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS), z=RIB_HEIGHT - RIB_HEIGHT + BRACKET_THICKNESS)
ribs = s3d.extrude("Rib", s3d.poly([(0, 0), (0, RIB_HEIGHT), (BRACKET_THICKNESS, 0)]), RIB_BASE, both=True)
ribs = s3d.at(ribs, ry=90, on=s3d.grid(RIB_COUNT, 1, BRACKET_WIDTH / RIB_COUNT))
ribs = s3d.at(ribs, z=BRACKET_THICKNESS)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y, on=base.face("top")))