import sand3d as s3d
import math

BASE_RADIUS = 30.0
GEAR_HEIGHT = 15.0
TOOTH_HEIGHT = 5.0
NUM_TEETH = 20
CHAMFER_SIZE = 0.5
BORE_DIAMETER = 10.0
PORT_RADIUS = 2.0
PORT_COUNT = 8
PORT_DEPTH = 3.0

TOOTH_PITCH = 2 * math.pi * BASE_RADIUS / NUM_TEETH
TOOTH_WIDTH = TOOTH_PITCH * 0.6

gear = s3d.cylinder("gear", 2 * BASE_RADIUS, GEAR_HEIGHT)
tooth = s3d.extrude("tooth", s3d.rect(TOOTH_WIDTH, GEAR_HEIGHT, chamfer=CHAMFER_SIZE), TOOTH_HEIGHT)
teeth = s3d.at(tooth, x=BASE_RADIUS, on=s3d.ring(NUM_TEETH, 0))
s3d.join(gear, teeth)
s3d.hole(gear, BORE_DIAMETER)