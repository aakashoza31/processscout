import sand3d as s3d

LENGTH = 80.0
WIDTH = 50.0
HEIGHT = 30.0
WALL_THICKNESS = 2.5
LIP_THICKNESS = 3.0
LIP_CHAMFER = 0.5
LATCH_WIDTH = 10.0
LATCH_HEIGHT = 12.0
LATCH_THICKNESS = 2.0
LATCH_FLEX_HEIGHT = 6.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = WALL_THICKNESS + 5.0

body = s3d.box("body", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
lip = s3d.at(s3d.box("front lip", LENGTH - 2 * WALL_THICKNESS, LIP_THICKNESS, LIP_THICKNESS), y=WIDTH / 2 + LIP_THICKNESS / 2, z=HEIGHT / 2 - LIP_THICKNESS / 2)
s3d.chamfer(lip, LIP_CHAMFER)
s3d.join(body, lip)
latch_center_height = HEIGHT / 2 - LATCH_HEIGHT / 2 - WALL_THICKNESS
latch = s3d.at(s3d.box("latch", LATCH_THICKNESS, LATCH_WIDTH, LATCH_HEIGHT), x=LENGTH / 2 + LATCH_THICKNESS / 2, z=latch_center_height - LATCH_HEIGHT / 2)
s3d.join(body, latch)
flex_cut_depth = LATCH_THICKNESS - 0.2
flex_cut = s3d.at(s3d.box("latch flex relief", flex_cut_depth + WALL_THICKNESS, LATCH_WIDTH - 2 * WALL_THICKNESS, LATCH_FLEX_HEIGHT), x=LENGTH / 2 + LATCH_THICKNESS - flex_cut_depth / 2, z=latch_center_height - LATCH_FLEX_HEIGHT / 2)
s3d.cut(body, flex_cut)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))