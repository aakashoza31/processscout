import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 70.0
WALL_THICKNESS = 4.0
INNER_DIAMETER = 20.0
FLANGE_EXTRA_RADIUS = 5.0
FLANGE_HEIGHT = 8.0
CHAMFER_DISTANCE = 1.5
MOUNT_HOLE_RADIUS = 2.0
MOUNT_HOLE_COUNT = 6
MOUNT_HOLE_OFFSET = 35.0

outer_radius = OUTER_DIAMETER / 2
flange_radius = outer_radius + FLANGE_EXTRA_RADIUS
inner_wall_radius = outer_radius - WALL_THICKNESS
total_length = LENGTH + 2 * FLANGE_HEIGHT
body = s3d.tube("body", OUTER_DIAMETER, 2 * inner_wall_radius, LENGTH)
top = s3d.at(s3d.cylinder("top flange", 2 * flange_radius, FLANGE_HEIGHT), z=LENGTH)
bottom = s3d.at(s3d.cylinder("bottom flange", 2 * flange_radius, FLANGE_HEIGHT), z=-FLANGE_HEIGHT)
s3d.join(body, top, bottom)
s3d.hole(body, INNER_DIAMETER, depth=total_length, on=(0, 0, LENGTH / 2))
s3d.hole(body, 2 * MOUNT_HOLE_RADIUS, depth=FLANGE_HEIGHT + 2, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET).move(z=LENGTH + FLANGE_HEIGHT / 2))
s3d.hole(body, 2 * MOUNT_HOLE_RADIUS, depth=FLANGE_HEIGHT + 2, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET).move(z=-FLANGE_HEIGHT / 2))
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
