import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 15.0
RING_THICKNESS = 5.0
VENT_HOLE_DIA = 6.0
VENT_HOLE_COUNT = 12
MOUNT_HOLE_DIA = 8.0
MOUNT_HOLE_OFFSET = 20.0
CHAMFER_DIST = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
hole_pattern_radius = (outer_radius + inner_radius) / 2
overall_height = RING_THICKNESS + 2 * WALL_THICKNESS

body = s3d.cylinder("body", OUTER_DIAMETER, overall_height)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, RING_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_DIST, angle=30)
s3d.hole(body, VENT_HOLE_DIA, depth=overall_height, on=s3d.ring(VENT_HOLE_COUNT, hole_pattern_radius))
s3d.hole(body, MOUNT_HOLE_DIA, on=[(-MOUNT_HOLE_OFFSET, 0), (MOUNT_HOLE_OFFSET, 0), (0, -MOUNT_HOLE_OFFSET), (0, MOUNT_HOLE_OFFSET)])