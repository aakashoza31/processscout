import sand3d as s3d

OUTER_RADIUS = 75
INNER_RADIUS = 74.5
THICKNESS = 2
OFFSET_DISTANCE = 25
SEGMENT_COUNT = 128

ring = s3d.extrude("annular_extrusion", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.at(ring, z=OFFSET_DISTANCE)