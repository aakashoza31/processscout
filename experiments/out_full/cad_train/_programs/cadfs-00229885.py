import sand3d as s3d
OUTER_RADIUS = 15.38
MIDDLE_RADIUS = 13.2
INNER_RADIUS = 10.45
OUTER_DEPTH = 43.96
MIDDLE_DEPTH = 68.0
TOTAL_DEPTH = 152.8
SEGMENT_COUNT = 96
base = s3d.extrude("outer", s3d.circle(OUTER_RADIUS * 2), OUTER_DEPTH)
mid = s3d.at(s3d.extrude("middle", s3d.circle(MIDDLE_RADIUS * 2), MIDDLE_DEPTH - OUTER_DEPTH), z=OUTER_DEPTH)
top = s3d.at(s3d.extrude("inner", s3d.circle(INNER_RADIUS * 2), TOTAL_DEPTH - MIDDLE_DEPTH), z=MIDDLE_DEPTH)
s3d.join(base, mid, top)