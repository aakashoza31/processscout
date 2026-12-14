import sand3d as s3d

INNER_RADIUS = 1.651
OUTER_RADIUS = 2.921
EXTRUDE_DEPTH = 5.08
OFFSET_DISTANCE = 25.4
SEGMENT_COUNT = 96

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), EXTRUDE_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
