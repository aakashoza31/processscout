import sand3d as s3d
import math

ARM_TOTAL_LENGTH = 80.0
CURVE_RADIUS = 15.0
ARM_THICKNESS = 12.0
ARM_DEPTH = 8.0
HOLE_DIAMETER = 6.0
HOLE_POSITION_ALONG = 30.0
CHAMFER_SIZE = 1.5
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0

BASE_LENGTH = ARM_TOTAL_LENGTH - CURVE_RADIUS
ARC_RADIUS = math.sqrt((CURVE_RADIUS / 2) ** 2 + (ARM_THICKNESS / 4) ** 2)
ARC_ANGLE = math.degrees(math.atan2(ARM_THICKNESS / 4, CURVE_RADIUS / 2))

outline = s3d.poly([
    (-ARM_TOTAL_LENGTH / 2, -ARM_THICKNESS / 2),
    (-CURVE_RADIUS / 2, -ARM_THICKNESS / 2),
    s3d.arc(center=(BASE_LENGTH / 2, -ARM_THICKNESS / 4), r=ARC_RADIUS, start=180 + ARC_ANGLE, end=360 - ARC_ANGLE),
    s3d.arc(center=(BASE_LENGTH / 2, ARM_THICKNESS / 4), r=ARC_RADIUS, start=-ARC_ANGLE, end=180 - ARC_ANGLE),
    (-ARM_TOTAL_LENGTH / 2, ARM_THICKNESS / 2),
])
arm = s3d.at(s3d.extrude('arm', outline, ARM_DEPTH), z=RIB_HEIGHT / 2)
ribs = s3d.at(s3d.box('rib', ARM_DEPTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING).move(x=-12), z=0)
s3d.join(arm, ribs)
s3d.hole(arm, HOLE_DIAMETER, on=(HOLE_POSITION_ALONG - ARM_TOTAL_LENGTH / 2, 0))