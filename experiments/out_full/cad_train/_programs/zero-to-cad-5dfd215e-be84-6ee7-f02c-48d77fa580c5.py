import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 5.0
LATCH_WIDTH = 12.0
LATCH_HEIGHT = 8.0
LATCH_THICKNESS = 1.5
LATCH_OFFSET_FROM_TOP = 3.0

body = s3d.at(s3d.box("Housing", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT), y=-LATCH_THICKNESS / 2)
cavity = s3d.at(s3d.box("Interior cutter", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS, y=-LATCH_THICKNESS / 2)
s3d.cut(body, cavity)
opening_depth = OUTER_DEPTH - WALL_THICKNESS
opening = s3d.at(s3d.box("Front opening cutter", OUTER_WIDTH - 2 * WALL_THICKNESS, opening_depth, OUTER_HEIGHT - 2 * WALL_THICKNESS), y=OUTER_DEPTH / 2 - opening_depth / 2 - LATCH_THICKNESS / 2, z=WALL_THICKNESS)
s3d.cut(body, opening)
rib = s3d.at(s3d.box("Internal rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=OUTER_WIDTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2, z=(OUTER_HEIGHT - RIB_HEIGHT) / 2, y=-LATCH_THICKNESS / 2)
s3d.join(body, rib)
latch_center_z = OUTER_HEIGHT - WALL_THICKNESS - LATCH_OFFSET_FROM_TOP - LATCH_HEIGHT / 2
latch = s3d.at(s3d.box("Front latch", LATCH_WIDTH, LATCH_THICKNESS, LATCH_HEIGHT), y=OUTER_DEPTH / 2, z=latch_center_z)
s3d.chamfer(body, CHAMFER_SIZE, edges="Housing.cut")