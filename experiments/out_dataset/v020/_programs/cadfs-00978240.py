import sand3d as s3d

OUTER_RADIUS = 14.2875
WALL_THICKNESS = 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
HEIGHT = 100.0
SEGMENT_COUNT = 128

body = s3d.tube("ShelledCylinder", OUTER_RADIUS * 2, INNER_RADIUS * 2, HEIGHT)
floor = s3d.cylinder("floor", OUTER_RADIUS * 2, WALL_THICKNESS)
s3d.join(body, floor)