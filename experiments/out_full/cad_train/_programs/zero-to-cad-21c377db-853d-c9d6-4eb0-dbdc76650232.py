import sand3d as s3d
import math

BASE_RADIUS = 30
CONE_HEIGHT = 50
CONE_ANGLE = 45
NUM_RELIEF = 8
SLOT_WIDTH = 5
SLOT_LENGTH = 12
SLOT_DEPTH = 8
CHAMFER_DISTANCE = 0.5
SHAFT_DIAMETER = 6

TOP_RADIUS = BASE_RADIUS + CONE_HEIGHT * math.tan(math.radians(CONE_ANGLE))
body = s3d.extrude("Gear", s3d.circle(2 * BASE_RADIUS), CONE_HEIGHT, taper=-CONE_ANGLE)
s3d.hole(body, SHAFT_DIAMETER)
slot = s3d.at(s3d.box("relief slot", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH), z=-SLOT_LENGTH / 2, on=s3d.ring(NUM_RELIEF, BASE_RADIUS - SLOT_DEPTH / 2))
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom", angle=30)