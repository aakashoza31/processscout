import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
LIP_HEIGHT = 5.0
LIP_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0

inner_radius = ARM_WIDTH / 2.0
outer_radius = inner_radius + LIP_HEIGHT
half_thick = LIP_THICKNESS / 2.0
arm_center_x = -ARM_LENGTH / 2.0
z_lift = half_thick

arm = s3d.extrude("arm", s3d.rect(ARM_LENGTH, ARM_WIDTH, r=FILLET_RADIUS), ARM_THICKNESS)
s3d.at(arm, x=arm_center_x, z=z_lift)
s3d.hole(arm, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=arm_center_x))
s3d.chamfer(arm, CHAMFER_DISTANCE, edges="top bottom")
lip_profile = s3d.poly([(inner_radius + CHAMFER_DISTANCE, -half_thick), (outer_radius - CHAMFER_DISTANCE, -half_thick), (outer_radius, -half_thick + CHAMFER_DISTANCE), (outer_radius, half_thick - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, half_thick), (inner_radius + CHAMFER_DISTANCE, half_thick), (inner_radius, half_thick - CHAMFER_DISTANCE), (inner_radius, -half_thick + CHAMFER_DISTANCE)])
lip = s3d.revolve("lip", lip_profile)
s3d.transform(lip, x=ARM_LENGTH / 2.0 - ARM_LENGTH / 2.0, z=z_lift)
s3d.join(arm, lip)