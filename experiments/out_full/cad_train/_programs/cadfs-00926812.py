import sand3d as s3d

BAR_WIDTH = 25.4
BAR_THICKNESS = 4
BAR_LENGTH = 558.8
HOLE_DIAMETER = 3.61
HOLE_X = 4.75
HOLE_END_OFFSET = 270.4
HOLE_INNER_OFFSET = 245

bar = s3d.box("Bar", BAR_WIDTH, BAR_LENGTH, BAR_THICKNESS)
s3d.hole(bar, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_X).move(y=-HOLE_END_OFFSET))
s3d.hole(bar, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_X).move(y=-HOLE_INNER_OFFSET))
s3d.hole(bar, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_X).move(y=HOLE_INNER_OFFSET))
s3d.hole(bar, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_X).move(y=HOLE_END_OFFSET))