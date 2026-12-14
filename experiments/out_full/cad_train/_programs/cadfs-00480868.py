import sand3d as s3d

OUTER_HALF_LENGTH = 55.0
OUTER_HALF_WIDTH = 5.0
INNER_HALF_WIDTH = 2.3
INNER_RIGHT_X = 52.3
EXTRUSION_DEPTH = 15.0
SEGMENT_COUNT = 64
BOOLEAN_MARGIN = 1.0

outer = s3d.extrude("ExtrudedRoundedChannel", s3d.rect(2 * OUTER_HALF_LENGTH, 2 * OUTER_HALF_WIDTH), EXTRUSION_DEPTH)
round_end = s3d.at(s3d.cylinder("OuterRound", 2 * OUTER_HALF_WIDTH, EXTRUSION_DEPTH), x=-OUTER_HALF_LENGTH)
s3d.join(outer, round_end)
inner_length = INNER_RIGHT_X + OUTER_HALF_LENGTH
inner = s3d.extrude("InnerProfile", s3d.rect(inner_length, 2 * INNER_HALF_WIDTH), EXTRUSION_DEPTH + 2 * BOOLEAN_MARGIN)
inner = s3d.at(inner, x=(INNER_RIGHT_X - OUTER_HALF_LENGTH) / 2 + OUTER_HALF_WIDTH / 2, z=-BOOLEAN_MARGIN)
inner_round = s3d.at(s3d.cylinder("InnerRound", 2 * INNER_HALF_WIDTH, EXTRUSION_DEPTH + 2 * BOOLEAN_MARGIN), x=-OUTER_HALF_LENGTH, z=-BOOLEAN_MARGIN)
s3d.join(inner, inner_round)
s3d.cut(outer, inner)
s3d.at(outer, x=OUTER_HALF_WIDTH / 2)