import sand3d as s3d
import math

TEETH = 20
BELT_WIDTH = 6.0
BORE_DIAMETER = 8.0
CORE_RADIUS = 9.17
TOOTH_TIP_RADIUS = 10.43
FLANGE_RADIUS = 11.0
LOWER_Z = -11.0
LOWER_SHOULDER_Z = -3.0
UPPER_SHOULDER_Z = 3.0
UPPER_Z = 4.5
SIDE_HOLE_DIAMETER = 2.4
SIDE_HOLE_Z = -7.0

TOOTH_RADIAL_DEPTH = TOOTH_TIP_RADIUS - CORE_RADIUS
TOOTH_WIDTH_ANGLE = 360 / TEETH * 0.48
TOOTH_WIDTH = 2 * TOOTH_TIP_RADIUS * math.sin(math.radians(TOOTH_WIDTH_ANGLE / 2))
LOWER_FLANGE_DEPTH = LOWER_SHOULDER_Z - LOWER_Z
UPPER_FLANGE_DEPTH = UPPER_Z - UPPER_SHOULDER_Z
TOOTH_CENTER_RADIUS = CORE_RADIUS + TOOTH_RADIAL_DEPTH / 2 - 0.01

body = s3d.at(s3d.cylinder('pulley body', 2 * CORE_RADIUS, BELT_WIDTH), z=8)
teeth = s3d.at(s3d.box('tooth', TOOTH_RADIAL_DEPTH, TOOTH_WIDTH, BELT_WIDTH), on=s3d.ring(TEETH, TOOTH_CENTER_RADIUS), z=5)
s3d.join(body, teeth)
lower = s3d.at(s3d.cylinder('lower flange', 2 * FLANGE_RADIUS, LOWER_FLANGE_DEPTH), z=0)
upper = s3d.at(s3d.cylinder('upper flange', 2 * FLANGE_RADIUS, UPPER_FLANGE_DEPTH), z=14)
s3d.join(body, lower, upper)
s3d.hole(body, BORE_DIAMETER)
s3d.hole(body, SIDE_HOLE_DIAMETER, on=s3d.Frame((0, 0, 4), (1, 0, 0)))
s3d.hole(body, SIDE_HOLE_DIAMETER, on=s3d.Frame((0, 0, 4), (0, 1, 0)))