import sand3d as s3d

SHAFT_LENGTH = 60.0
SHAFT_RADIUS_BASE = 10.0
SHAFT_RADIUS_TOP = 6.0
ARM_LENGTH = 30.0
ARM_WIDTH = 12.0
ARM_THICKNESS = 15.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 4.0

shaft_profile = [(0, 0), (SHAFT_RADIUS_BASE - CHAMFER_DISTANCE, 0), (SHAFT_RADIUS_BASE, CHAMFER_DISTANCE), (SHAFT_RADIUS_TOP + CHAMFER_DISTANCE, SHAFT_LENGTH - CHAMFER_DISTANCE), (SHAFT_RADIUS_TOP - CHAMFER_DISTANCE, SHAFT_LENGTH), (0, SHAFT_LENGTH)]
part = s3d.revolve("shaft", shaft_profile)
arm = s3d.extrude("arm", s3d.rect(ARM_LENGTH, ARM_WIDTH, r=FILLET_RADIUS), ARM_THICKNESS)
arm = s3d.at(arm, x=SHAFT_RADIUS_BASE)
arm90 = s3d.transform(s3d.copy(arm), rz=90)
arm180 = s3d.transform(s3d.copy(arm), rz=180)
arm270 = s3d.transform(s3d.copy(arm), rz=270)
part = s3d.join(part, arm, arm90, arm180, arm270)
holes = s3d.ring(4, SHAFT_RADIUS_BASE + ARM_LENGTH / 2).move(z=ARM_THICKNESS / 2)
s3d.hole(part, HOLE_DIAMETER, on=holes, depth=ARM_THICKNESS + 2 * CHAMFER_DISTANCE)