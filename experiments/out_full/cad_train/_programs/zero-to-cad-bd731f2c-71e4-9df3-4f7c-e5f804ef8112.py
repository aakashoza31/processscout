import sand3d as s3d
import math

BASE_RADIUS = 30.0
TOOTH_HEIGHT = 8.0
BASE_THICKNESS = 6.0
NUM_TEETH = 12
CENTRAL_BORE_DIAMETER = 10.0
CHAMFER_SIZE = 0.5
OUTER_RADIUS = BASE_RADIUS + TOOTH_HEIGHT
TOOTH_OVERLAP = CHAMFER_SIZE
TOOTH_INNER_RADIUS = BASE_RADIUS - TOOTH_OVERLAP
HALF_ANGLE = (360.0 / NUM_TEETH) * 0.4
INNER_X = TOOTH_INNER_RADIUS * math.cos(math.radians(HALF_ANGLE))
INNER_Y = TOOTH_INNER_RADIUS * math.sin(math.radians(HALF_ANGLE))
OUTER_X = OUTER_RADIUS * math.cos(math.radians(HALF_ANGLE))
OUTER_Y = OUTER_RADIUS * math.sin(math.radians(HALF_ANGLE))

gear = s3d.cylinder("gear", BASE_RADIUS * 2, BASE_THICKNESS)
tooth = s3d.extrude("tooth", s3d.poly([(INNER_X, -INNER_Y), (OUTER_X, -OUTER_Y), (OUTER_X, OUTER_Y), (INNER_X, INNER_Y)]), BASE_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH * 2, 0))
s3d.join(gear, teeth)
s3d.hole(gear, CENTRAL_BORE_DIAMETER)
s3d.chamfer(gear, CHAMFER_SIZE, angle=45)