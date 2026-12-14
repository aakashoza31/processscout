import sand3d as s3d

HALF_WIDTH = 47.85
HALF_DEPTH = 44.64
BODY_DEPTH = 110.2
NOTCH_INNER_X = 14.4
NOTCH_INNER_Y = 17.29
NOTCH_DEPTH = 35

body = s3d.box("Body", 2 * HALF_WIDTH, 2 * HALF_DEPTH, BODY_DEPTH)
notch_width = HALF_WIDTH - NOTCH_INNER_X
notch_height_y = HALF_DEPTH - NOTCH_INNER_Y
notch = s3d.at(
    s3d.box("NotchTool", notch_width, notch_height_y, NOTCH_DEPTH),
    x=NOTCH_INNER_X + notch_width / 2,
    y=NOTCH_INNER_Y + notch_height_y / 2,
    z=BODY_DEPTH - NOTCH_DEPTH,
)
s3d.cut(body, notch)