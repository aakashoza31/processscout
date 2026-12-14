import sand3d as s3d
import math

TEETH = 18
MODULE = 2.5
GEAR_HEIGHT = 12.0
CHAMFER = 0.5

PITCH_RADIUS = MODULE * TEETH / 2
OUTER_RADIUS = PITCH_RADIUS + MODULE
TOOTH_WIDTH = (2 * math.pi * PITCH_RADIUS) / (2 * TEETH) * 0.6
SLOT_DEPTH = MODULE
CUTTER_DEPTH = SLOT_DEPTH + 2 * CHAMFER
CUTTER_X = OUTER_RADIUS - SLOT_DEPTH / 2
CUTTER_Y = SLOT_DEPTH / 2 + CHAMFER
gear = s3d.cylinder("Gear", 2 * OUTER_RADIUS, GEAR_HEIGHT)
s3d.chamfer(gear, CHAMFER, edges="top bottom", angle=45)
cutter = s3d.box("Slot cutter", TOOTH_WIDTH, CUTTER_DEPTH, GEAR_HEIGHT)
cutter = s3d.at(cutter, x=CUTTER_X, y=CUTTER_Y, z=-GEAR_HEIGHT / 2)
s3d.cut(gear, s3d.at(cutter, on=s3d.ring(TEETH, 0)))