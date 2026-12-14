import sand3d as s3d

OUTER_WIDTH = 30.48
OUTER_HEIGHT = 149.86
WALL = 3.81
INNER_WIDTH = OUTER_WIDTH - 2 * WALL
INNER_HEIGHT = OUTER_HEIGHT - 2 * WALL
CUT_DEPTH = WALL + 2

frame = s3d.box("Frame", OUTER_WIDTH, OUTER_HEIGHT, OUTER_WIDTH)
inner = s3d.at(s3d.box("Interior", INNER_WIDTH, INNER_HEIGHT, INNER_WIDTH), z=WALL)
s3d.cut(frame, inner)
side_x = s3d.at(s3d.box("Side opening X", CUT_DEPTH, INNER_HEIGHT, INNER_WIDTH), x=OUTER_WIDTH / 2 - WALL / 2, z=WALL)
side_x_other = s3d.at(s3d.copy(side_x), x=-(OUTER_WIDTH / 2 - WALL / 2))
side_z_low = s3d.at(s3d.box("Side opening low", INNER_WIDTH, INNER_HEIGHT, CUT_DEPTH), z=0)
side_z_high = s3d.at(s3d.copy(side_z_low), z=OUTER_WIDTH - CUT_DEPTH)
s3d.cut(frame, side_x, side_x_other, side_z_low, side_z_high)
