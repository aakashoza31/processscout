import sand3d as s3d

OUTER_RADIUS = 33
INTERMEDIATE_RADIUS = 30
HOLE_RADIUS = 3
THICKNESS = 5
SEGMENT_COUNT = 96

plate = s3d.extrude("Mesh", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2)