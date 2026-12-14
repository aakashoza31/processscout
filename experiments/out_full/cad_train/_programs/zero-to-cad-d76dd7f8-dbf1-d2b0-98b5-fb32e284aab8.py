import sand3d as s3d
import math

CENTRAL_WIDTH = 30.0
ARM_WIDTH = 20.0
ARM_LENGTH = 40.0
THICKNESS = 10.0
SHAFT_DIAMETER = 12.0
SHAFT_LENGTH = 15.0
HOLE_DIAMETER = 6.0
COUNTERSINK_ANGLE = 82.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

half_center = CENTRAL_WIDTH / 2
half_arm = ARM_WIDTH / 2
reach = half_center + ARM_LENGTH
plate = s3d.extrude("Plate", s3d.poly([(half_arm, reach), (-half_arm, reach), (-half_arm, half_center), (-reach, half_arm), (-reach, -half_arm), (-half_center, -half_arm), (-half_arm, -reach), (half_arm, -reach), (half_arm, -half_center), (half_center, -half_arm), (reach, -half_arm), (reach, half_arm), (half_center, half_arm), (half_arm, half_center)]), THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.hole(plate, HOLE_DIAMETER, csk=(THICKNESS, COUNTERSINK_ANGLE), on=s3d.ring(4, reach))
s3d.at(plate, z=SHAFT_LENGTH)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_DIAMETER, SHAFT_LENGTH), z=0)
s3d.join(plate, shaft)