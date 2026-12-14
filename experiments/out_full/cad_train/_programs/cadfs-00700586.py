import sand3d as s3d

OUTER_RADIUS = 12.7
CENTER_HOLE_RADIUS = 3.429
MOUNT_HOLE_RADIUS = 1.7
SCALLOP_RADIUS = 0.889
MOUNT_HOLE_OFFSET = 6.4516
LENGTH = 15.24
PATTERN_COUNT = 48
SCALLOP_CENTER_X = -7.45
SCALLOP_CENTER_Y = 10.29

body = s3d.cylinder("body", 2 * OUTER_RADIUS, LENGTH)
s3d.hole(body, 2 * CENTER_HOLE_RADIUS)
s3d.hole(body, 2 * MOUNT_HOLE_RADIUS, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
scallop_radius_from_origin = (SCALLOP_CENTER_X ** 2 + SCALLOP_CENTER_Y ** 2) ** 0.5
s3d.hole(body, 2 * SCALLOP_RADIUS, on=s3d.ring(PATTERN_COUNT, scallop_radius_from_origin))