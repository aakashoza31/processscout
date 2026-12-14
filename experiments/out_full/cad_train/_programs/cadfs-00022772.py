import sand3d as s3d
OUTER_RADIUS = 19.05
INNER_RADIUS = 6.35
THICKNESS = 3.175
SEGMENT_COUNT = 96

washer = s3d.extrude("Washer", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(washer, 2 * INNER_RADIUS)