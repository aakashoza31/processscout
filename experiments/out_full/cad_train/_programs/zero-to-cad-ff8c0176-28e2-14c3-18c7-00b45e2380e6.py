import sand3d as s3d

OUTER_RADIUS = 45
FLANGE_OUTER_RADIUS = 55
FLANGE_THICKNESS = 5
BODY_HEIGHT = 30
WALL_THICKNESS = 8
CENTRAL_HOLE_DIAMETER = 20
MOUNT_HOLE_DIAMETER = 8
MOUNT_HOLE_COUNT = 4
MOUNT_RADIUS = FLANGE_OUTER_RADIUS - WALL_THICKNESS / 2
CHAMFER_DIST = 2
TOTAL_LENGTH = FLANGE_THICKNESS + BODY_HEIGHT

part = s3d.cylinder("flange", 2 * FLANGE_OUTER_RADIUS, FLANGE_THICKNESS)
body = s3d.at(s3d.cylinder("body", 2 * OUTER_RADIUS, BODY_HEIGHT - CHAMFER_DIST), z=FLANGE_THICKNESS)
top = s3d.at(s3d.cone("top", 2 * OUTER_RADIUS, CHAMFER_DIST, d2=2 * (OUTER_RADIUS - CHAMFER_DIST)), z=FLANGE_THICKNESS + BODY_HEIGHT - CHAMFER_DIST)
s3d.join(part, body, top)

cavity_radius = OUTER_RADIUS - WALL_THICKNESS
cavity_height = BODY_HEIGHT - 2 * WALL_THICKNESS
cavity_bottom = FLANGE_THICKNESS + WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", 2 * cavity_radius, cavity_height), z=cavity_bottom)
s3d.cut(part, cavity)
side_plane = s3d.Frame((0, -TOTAL_LENGTH / 2, 0), normal=(0, 1, 0))
s3d.hole(part, CENTRAL_HOLE_DIAMETER, on=side_plane)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_RADIUS, on=side_plane))