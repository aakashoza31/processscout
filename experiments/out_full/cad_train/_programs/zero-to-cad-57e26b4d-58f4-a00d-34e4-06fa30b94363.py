import sand3d as s3d

BASE_SIDE = 80.0
BASE_THICKNESS = 8.0
STEP_SIDE = 40.0
STEP_HEIGHT = 12.0
OUTER_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 1.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = STEP_HEIGHT - 2.0
RADIAL_PATTERN_RADIUS = STEP_SIDE / 2 - 5.0
RADIAL_HOLE_COUNT = 6
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 10.0

base = s3d.box("base", BASE_SIDE, BASE_SIDE, BASE_THICKNESS)
s3d.fillet(base, OUTER_FILLET_RADIUS, edges="all")
step = s3d.at(s3d.box("step", STEP_SIDE, STEP_SIDE, STEP_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(step, EDGE_CHAMFER, edges="all")
s3d.join(base, step)
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.ring(RADIAL_HOLE_COUNT, RADIAL_PATTERN_RADIUS).offset(BASE_THICKNESS + STEP_HEIGHT - BLIND_HOLE_DEPTH))
mount_coordinate = BASE_SIDE / 2 - MOUNT_HOLE_OFFSET
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-mount_coordinate, -mount_coordinate), (mount_coordinate, -mount_coordinate), (-mount_coordinate, mount_coordinate), (mount_coordinate, mount_coordinate)])