import sand3d as s3d

TOTAL_HEIGHT = 80.0
BOTTOM_DIAMETER = 60.0
TOP_WIDTH = 70.0
WALL_THICKNESS = 5.0
GROOVE_WIDTH = 20.0
GROOVE_DEPTH = 3.0
GROOVE_LENGTH = 30.0
GROOVE_START_Z = 25.0

outer = s3d.loft("outer", s3d.at(s3d.circle(BOTTOM_DIAMETER), z=0), s3d.at(s3d.rect(TOP_WIDTH, TOP_WIDTH), z=TOTAL_HEIGHT))
inner = s3d.loft("inner", s3d.at(s3d.circle(BOTTOM_DIAMETER - 2 * WALL_THICKNESS), z=0), s3d.at(s3d.rect(TOP_WIDTH - 2 * WALL_THICKNESS, TOP_WIDTH - 2 * WALL_THICKNESS), z=TOTAL_HEIGHT))
s3d.cut(outer, inner)
cutter = s3d.at(s3d.box("groove cutter", GROOVE_DEPTH, GROOVE_WIDTH, GROOVE_LENGTH + 2 * WALL_THICKNESS), x=TOP_WIDTH / 2 - GROOVE_DEPTH / 2, z=GROOVE_START_Z + GROOVE_LENGTH / 2)
s3d.cut(outer, cutter)