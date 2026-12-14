import sand3d as s3d

BODY_LENGTH = 80.0
BODY_OD = 40.0
WALL_THICKNESS = 5.0
BORE_DIAMETER = 20.0
INLET_CHAMFER = 2.0
SENSOR_POCKET_WIDTH = 25.0
SENSOR_POCKET_HEIGHT = 20.0
SENSOR_POCKET_DEPTH = 15.0
SENSOR_CORNER_RADIUS = 3.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
FLANGE_EXTRA_RADIUS = 10.0
FLANGE_THICKNESS = 5.0

outer_radius = BODY_OD / 2
inner_radius = outer_radius - WALL_THICKNESS
flange_radius = outer_radius + FLANGE_EXTRA_RADIUS
body_half_length = BODY_LENGTH / 2
chamfer_start_z = body_half_length - INLET_CHAMFER
chamfer_outer_radius = outer_radius - INLET_CHAMFER
chamfer_inner_radius = inner_radius + INLET_CHAMFER
body = s3d.revolve("Tube", [(inner_radius, 0), (outer_radius, 0), (outer_radius, BODY_LENGTH - INLET_CHAMFER), (chamfer_outer_radius, BODY_LENGTH), (chamfer_inner_radius, BODY_LENGTH), (inner_radius, BODY_LENGTH - INLET_CHAMFER)])
flange = s3d.at(s3d.cylinder("Flange", 2 * flange_radius, FLANGE_THICKNESS), z=BODY_LENGTH)
s3d.join(body, flange)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING), depth=BODY_LENGTH + 2 * FLANGE_THICKNESS)
s3d.at(body, z=0)
