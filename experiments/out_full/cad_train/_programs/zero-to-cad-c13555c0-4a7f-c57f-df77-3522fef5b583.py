import sand3d as s3d

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
HEIGHT = 30.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 15.0

part = s3d.cylinder("Part", OUTER_DIAMETER, HEIGHT)
inner = s3d.at(s3d.cylinder("inner cutter", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, inner)
pocket = s3d.at(s3d.box("pocket", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH), y=HEIGHT / 2 - POCKET_HEIGHT / 2, z=HEIGHT - POCKET_DEPTH)
s3d.cut(part, pocket)