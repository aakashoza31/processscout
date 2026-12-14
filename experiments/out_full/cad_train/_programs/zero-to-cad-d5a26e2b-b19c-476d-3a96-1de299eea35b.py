import sand3d as s3d
import math

OUTER_DIAMETER = 80
BODY_LENGTH = 60
INNER_BASE_DIAMETER = 30
STEP_LENGTH = 20
INNER_STEP_DIAMETER = 20
GEAR_TOOTH_COUNT = 20
GEAR_TOOTH_HEIGHT = 5
CHAMFER_DISTANCE = 1

body = s3d.cylinder("Body", OUTER_DIAMETER, BODY_LENGTH)
s3d.hole(body, INNER_BASE_DIAMETER, depth=BODY_LENGTH)
tooth_width = math.pi * OUTER_DIAMETER / GEAR_TOOTH_COUNT * 0.6
tooth_radial = GEAR_TOOTH_HEIGHT * 2
tooth_height = GEAR_TOOTH_HEIGHT * 1.5
tooth = s3d.box("tooth", tooth_radial, tooth_width, tooth_height)
teeth = s3d.at(tooth, on=s3d.ring(GEAR_TOOTH_COUNT, OUTER_DIAMETER / 2), z=(BODY_LENGTH-tooth_height)/2)
s3d.join(body, teeth)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side")