import sand3d as s3d

WIDTH = 15.0
LENGTH = 15.8
HEIGHT = 11.0
CORNER_RADIUS = 2.0
HOLE_RADIUS = 1.6
GROOVE_DEPTH = 1.0
GROOVE_WIDTH = 0.5
GROOVE_END_Y = 1.9

body = s3d.extrude("Block", s3d.rect(WIDTH, LENGTH, r=CORNER_RADIUS), HEIGHT)
s3d.hole(body, 2 * HOLE_RADIUS)
groove_length = LENGTH / 2 - GROOVE_END_Y
groove_center_y = (LENGTH / 2 + GROOVE_END_Y) / 2
groove_tool = s3d.box("groove", GROOVE_WIDTH, groove_length, GROOVE_DEPTH)
groove_tool = s3d.at(groove_tool, z=HEIGHT - GROOVE_DEPTH)
x_frames = s3d.grid(7, 1, 2.0)
s3d.cut(body, s3d.at(s3d.copy(groove_tool), on=x_frames.move(y=groove_center_y)))
s3d.cut(body, s3d.at(groove_tool, on=x_frames.move(y=-groove_center_y)))