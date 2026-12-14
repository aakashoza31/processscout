import sand3d as s3d

OUTER_RADIUS = 14
SHOULDER_RADIUS = 11
HOLE_RADIUS = 7
OUTER_DEPTH = 10
INNER_DEPTH = 3
SEGMENT_COUNT = 96

part = s3d.cylinder("Part", OUTER_RADIUS * 2, OUTER_DEPTH)
s3d.hole(part, HOLE_RADIUS * 2)
s3d.pocket(part, s3d.circle(SHOULDER_RADIUS * 2), depth=OUTER_DEPTH - INNER_DEPTH, on=part.face("top"))