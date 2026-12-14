import sand3d as s3d
INNER_RADIUS = 2.45
OUTER_RADIUS = 5.93
LENGTH = 76.2
SEGMENT_COUNT = 64

tube = s3d.extrude("Tube", s3d.circle(OUTER_RADIUS * 2), LENGTH)
s3d.hole(tube, INNER_RADIUS * 2)