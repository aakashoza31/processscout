import sand3d as s3d
OUTER_RADIUS = 18.5
INNER_RADIUS = 7.5
HEIGHT = 10.5
SEGMENT_COUNT = 96

ring = s3d.extrude("Mesh", s3d.circle(OUTER_RADIUS * 2), HEIGHT)
s3d.hole(ring, INNER_RADIUS * 2)