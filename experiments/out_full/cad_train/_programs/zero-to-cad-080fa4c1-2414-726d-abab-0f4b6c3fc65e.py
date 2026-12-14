import sand3d as s3d

OUTER_DIAMETER = 80
HOUSING_LENGTH = 70
WALL_THICKNESS = 5
GROOVE_DEPTH = 3
GROOVE_WIDTH = 8
BORE_DIAMETER = 20
CHAMFER_DISTANCE = 2
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 30

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
groove_radius = outer_radius - GROOVE_DEPTH
cutter_depth = HOUSING_LENGTH + 2 * WALL_THICKNESS

body = s3d.cylinder("Housing", OUTER_DIAMETER, HOUSING_LENGTH)
cavity = s3d.at(s3d.cylinder("Internal cavity", inner_radius * 2, HOUSING_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove = s3d.at(s3d.cylinder("Groove", groove_radius * 2, GROOVE_WIDTH), y=HOUSING_LENGTH / 2, z=GROOVE_WIDTH / 2)
s3d.cut(body, groove)
s3d.hole(body, BORE_DIAMETER, depth=cutter_depth)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=cutter_depth, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS).move(z=HOUSING_LENGTH))