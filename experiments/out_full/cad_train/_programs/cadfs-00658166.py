import sand3d as s3d

OUTER_RADIUS = 75
INNER_RADIUS = 73.5
THICKNESS = 0.3
OFFSET_DISTANCE = 25
SEGMENT_COUNT = 128

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.cut(ring, s3d.cylinder("inner_tool", INNER_RADIUS * 2, THICKNESS))