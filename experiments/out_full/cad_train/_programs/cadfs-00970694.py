import sand3d as s3d
OUTER_HALF_WIDTH = 20.0
OUTER_LENGTH = 80.0
END_BAR_LENGTH = 5.0
CHANNEL_INNER_X = 2.2
CHANNEL_OUTER_X = 12.4
CHANNEL_WIDTH = CHANNEL_OUTER_X - CHANNEL_INNER_X
CHANNEL_LENGTH = OUTER_LENGTH - 2.0 * END_BAR_LENGTH
EXTRUSION_OFFSET = 25.0
EXTRUSION_DEPTH = 15.0
CHAMFER_WIDTH = 1.0

body = s3d.extrude("Part", s3d.poly([(-OUTER_HALF_WIDTH, 0), (OUTER_HALF_WIDTH, 0), (OUTER_HALF_WIDTH, OUTER_LENGTH), (-OUTER_HALF_WIDTH, OUTER_LENGTH)]), EXTRUSION_DEPTH)
left_opening = s3d.extrude("left opening", s3d.rect(CHANNEL_WIDTH, CHANNEL_LENGTH), EXTRUSION_DEPTH)
left_opening = s3d.at(left_opening, x=-(CHANNEL_INNER_X + CHANNEL_WIDTH / 2), y=OUTER_LENGTH / 2, z=0)
right_opening = s3d.extrude("right opening", s3d.rect(CHANNEL_WIDTH, CHANNEL_LENGTH), EXTRUSION_DEPTH)
right_opening = s3d.at(right_opening, x=CHANNEL_INNER_X + CHANNEL_WIDTH / 2, y=OUTER_LENGTH / 2, z=0)
s3d.cut(body, left_opening, right_opening)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top")