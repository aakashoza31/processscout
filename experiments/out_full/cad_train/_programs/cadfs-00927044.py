import sand3d as s3d

HALF_WIDTH = 127.0
POST_OFFSET = 95.25
POST_RADIUS = 31.75
SHELL_OFFSET = 25.4
SHELL_DEPTH = 254.0
POST_DEPTH = 304.8
WALL_THICKNESS = 12.7

lower = s3d.box("lower plate", 2 * HALF_WIDTH, 2 * HALF_WIDTH, WALL_THICKNESS)
s3d.at(lower, z=SHELL_OFFSET)
upper = s3d.box("upper plate", 2 * HALF_WIDTH, 2 * HALF_WIDTH, WALL_THICKNESS)
s3d.at(upper, z=SHELL_OFFSET + SHELL_DEPTH - WALL_THICKNESS)
posts = s3d.at(s3d.cylinder("corner posts", 2 * POST_RADIUS, POST_DEPTH), z=SHELL_OFFSET, on=s3d.grid(2, 2, 2 * POST_OFFSET, 2 * POST_OFFSET))
s3d.join(lower, upper, posts)