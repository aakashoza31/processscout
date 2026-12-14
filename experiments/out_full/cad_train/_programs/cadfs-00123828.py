import sand3d as s3d
OUTER_RADIUS = 4
INNER_RADIUS = 1.75
THICKNESS = 0.6
SEGMENT_COUNT = 96

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)
