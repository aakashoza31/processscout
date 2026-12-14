import sand3d as s3d

OUTER_RADIUS = 27.78
BORE_RADIUS = 11.91
PLATE_THICKNESS = 9.525
GROOVE_INNER_RADIUS = 21.43
GROOVE_BOTTOM = 1.5875
GROOVE_TOP = 7.9375
BOLT_OFFSET = 12.35
BOLT_RADIUS = 2.15
BOLT_COUNT = 4

groove_depth = GROOVE_TOP - GROOVE_BOTTOM
part = s3d.cylinder("Part", 2 * OUTER_RADIUS, PLATE_THICKNESS)
s3d.hole(part, 2 * BORE_RADIUS)
groove_tool = s3d.at(s3d.tube("Groove", 2 * (OUTER_RADIUS + 1), 2 * GROOVE_INNER_RADIUS, groove_depth), z=GROOVE_BOTTOM)
s3d.cut(part, groove_tool)
s3d.hole(part, 2 * BOLT_RADIUS, on=s3d.ring(BOLT_COUNT, BOLT_OFFSET))