import sand3d as s3d
import math

MODULE = 2.0
NUM_TEETH = 16
GEAR_THICKNESS = 10.0
BASE_RADIUS = 30.0
TOOTH_HEIGHT = 5.0
HUB_RADIUS = 15.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_LENGTH = 20.0
CHAMFER_DIM = 0.5

TOOTH_WIDTH = (2 * math.pi * (BASE_RADIUS + TOOTH_HEIGHT)) / (NUM_TEETH * 2)
body = s3d.at(s3d.cylinder("gear body", 2 * BASE_RADIUS, GEAR_THICKNESS), z=5)
teeth = s3d.box("tooth", TOOTH_HEIGHT, TOOTH_WIDTH, GEAR_THICKNESS)
teeth = s3d.at(teeth, on=s3d.ring(NUM_TEETH, BASE_RADIUS + TOOTH_HEIGHT / 2 - 0.2), z=0)
s3d.join(body, teeth)
