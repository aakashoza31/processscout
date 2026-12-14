import sand3d as s3d
LENGTH_X = 80.0
LENGTH_Y = 60.0
HEIGHT = 20.0
SHELL_THICKNESS = 2.0
CHAMFER_SIZE = 1.0
RIB_BLOCK_WIDTH = 4.0
RIB_DEPTH = 2.0
RIB_HEIGHT = 5.0
RIB_COUNT_X = 4
RIB_COUNT_Y = 3
SLOT_WIDTH = 30.0
SLOT_HEIGHT = 10.0
RIB_SPACING_X = (LENGTH_X - 2 * SHELL_THICKNESS - RIB_BLOCK_WIDTH) / (RIB_COUNT_X - 1)
RIB_SPACING_Y = (LENGTH_Y - 2 * SHELL_THICKNESS - RIB_BLOCK_WIDTH) / (RIB_COUNT_Y - 1)
CUTTER_DEPTH = LENGTH_Y + 2 * SHELL_THICKNESS + 2 * RIB_DEPTH
WALL_HEIGHT = HEIGHT - SHELL_THICKNESS
body = s3d.at(s3d.box("top", LENGTH_X, LENGTH_Y, SHELL_THICKNESS), z=HEIGHT - SHELL_THICKNESS / 2)
walls = [s3d.at(s3d.box("wall x plus", SHELL_THICKNESS, LENGTH_Y, WALL_HEIGHT), x=LENGTH_X / 2 - SHELL_THICKNESS / 2, z=SHELL_THICKNESS / 2), s3d.at(s3d.box("wall x minus", SHELL_THICKNESS, LENGTH_Y, WALL_HEIGHT), x=-LENGTH_X / 2 + SHELL_THICKNESS / 2, z=SHELL_THICKNESS / 2), s3d.at(s3d.box("wall y plus", LENGTH_X - 2 * SHELL_THICKNESS, SHELL_THICKNESS, WALL_HEIGHT), y=LENGTH_Y / 2 - SHELL_THICKNESS / 2, z=SHELL_THICKNESS / 2), s3d.at(s3d.box("wall y minus", LENGTH_X - 2 * SHELL_THICKNESS, SHELL_THICKNESS, WALL_HEIGHT), y=-LENGTH_Y / 2 + SHELL_THICKNESS / 2, z=SHELL_THICKNESS / 2)]
s3d.join(body, walls)
x_rib_y_frames = s3d.grid(1, RIB_COUNT_Y, 0, RIB_SPACING_Y)
y_rib_x_frames = s3d.grid(RIB_COUNT_X, 1, RIB_SPACING_X, 0)
ribs_x = s3d.at(s3d.box("x wall rib", RIB_DEPTH, RIB_BLOCK_WIDTH, RIB_HEIGHT), x=LENGTH_X / 2 + RIB_DEPTH / 2, z=HEIGHT / 2, on=x_rib_y_frames)
ribs_x_other = s3d.at(s3d.box("x wall rib mirrored", RIB_DEPTH, RIB_BLOCK_WIDTH, RIB_HEIGHT), x=-LENGTH_X / 2 - RIB_DEPTH / 2, z=HEIGHT / 2, on=x_rib_y_frames)
ribs_y = s3d.at(s3d.box("y wall rib", RIB_BLOCK_WIDTH, RIB_DEPTH, RIB_HEIGHT), y=LENGTH_Y / 2 + RIB_DEPTH / 2, z=HEIGHT / 2, on=y_rib_x_frames)
ribs_y_other = s3d.at(s3d.box("y wall rib mirrored", RIB_BLOCK_WIDTH, RIB_DEPTH, RIB_HEIGHT), y=-LENGTH_Y / 2 - RIB_DEPTH / 2, z=HEIGHT / 2, on=y_rib_x_frames)
s3d.join(body, ribs_x, ribs_x_other, ribs_y, ribs_y_other)
s3d.cut(body, s3d.at(s3d.box("vent cutter", SLOT_WIDTH, CUTTER_DEPTH, SLOT_HEIGHT), z=HEIGHT / 2))
s3d.chamfer(body, CHAMFER_SIZE, edges="top")