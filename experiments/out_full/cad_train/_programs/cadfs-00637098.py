import sand3d as s3d

OUTER_RADIUS = 102.15
INNER_RADIUS = 51.76
DEPTH = 12.7
OFFSET_DISTANCE = 25.4
SEGMENT_COUNT = 128

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.at(ring, z=OFFSET_DISTANCE)