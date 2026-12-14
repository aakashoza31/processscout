import sand3d as s3d

OUTER_RADIUS = 39
INNER_RADIUS = 36
EXTRUDE_DEPTH = 90
OFFSET_DISTANCE = 25
SEGMENT_COUNT = 128

ring = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS), EXTRUDE_DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS)
s3d.at(ring, z=OFFSET_DISTANCE)