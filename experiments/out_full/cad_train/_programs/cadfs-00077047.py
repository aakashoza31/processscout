import sand3d as s3d

OUTER_HALF_X = 19.939
OUTER_HALF_Y = 16.51
INNER_HALF_X = 16.129
INNER_HALF_Y = 12.7
THICKNESS = 2.54
NOTCH_HALF_WIDTH = 3.048
CIRCLE_X = 9.525
CIRCLE_Y = 12.7
CIRCLE_RADIUS = 1.524

frame = s3d.extrude("Frame", s3d.rect(2 * OUTER_HALF_X, 2 * OUTER_HALF_Y), THICKNESS)
s3d.cut(frame, s3d.extrude("opening", s3d.rect(2 * INNER_HALF_X, 2 * INNER_HALF_Y), 2 * THICKNESS, both=True))
s3d.hole(frame, 2 * CIRCLE_RADIUS, on=s3d.grid(2, 2, 2 * CIRCLE_X, 2 * CIRCLE_Y))
notch_depth = OUTER_HALF_Y - INNER_HALF_Y
notch_center_y = -(OUTER_HALF_Y + INNER_HALF_Y) / 2
notch = s3d.at(s3d.box("notch", 2 * NOTCH_HALF_WIDTH, notch_depth, 2 * THICKNESS), y=notch_center_y, z=-THICKNESS / 2)
s3d.cut(frame, notch)