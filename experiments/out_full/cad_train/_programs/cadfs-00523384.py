import sand3d as s3d

OUTER_HALF = 508.0
INNER_EXTENT = 330.2
BEAM_WIDTH = OUTER_HALF - INNER_EXTENT
DEPTH = 177.8
OFFSET = 25.4
POST_WIDTH = 177.8
LOWER_LENGTH = 558.8
UPPER_START = 177.8
UPPER_END = 457.2
SECOND_DEPTH = 177.8

u_bottom = s3d.at(s3d.box("U bottom", 2 * OUTER_HALF, BEAM_WIDTH, DEPTH), y=-OUTER_HALF + BEAM_WIDTH / 2, z=OFFSET + LOWER_LENGTH)
u_top = s3d.at(s3d.box("U top", 2 * OUTER_HALF, BEAM_WIDTH, DEPTH), y=OUTER_HALF - BEAM_WIDTH / 2, z=OFFSET + LOWER_LENGTH)
u_left = s3d.at(s3d.box("U left", BEAM_WIDTH, 2 * INNER_EXTENT, DEPTH), x=-OUTER_HALF + BEAM_WIDTH / 2, z=OFFSET + LOWER_LENGTH)
lower = s3d.at(s3d.box("Lower profile extrusion", POST_WIDTH, SECOND_DEPTH, LOWER_LENGTH), y=-OUTER_HALF + SECOND_DEPTH / 2, z=0)
upper_height = UPPER_END - UPPER_START
upper = s3d.at(s3d.box("Upper profile extrusion", POST_WIDTH, SECOND_DEPTH, upper_height), y=-OUTER_HALF + SECOND_DEPTH / 2, z=UPPER_START + LOWER_LENGTH)
frame = s3d.join(u_bottom, u_top, u_left, upper)
s3d.merge(frame, lower)