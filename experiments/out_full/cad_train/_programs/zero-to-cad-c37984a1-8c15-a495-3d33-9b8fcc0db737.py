import sand3d as s3d
import math

GEAR_DIAMETER = 80.0
GEAR_THICKNESS = 15.0
HUB_DIAMETER = 30.0
HUB_SPLIT_WIDTH = 10.0
BORE_DIAMETER = 8.0
NUM_TEETH = 20
TOOTH_HEIGHT = 8.0
TOOTH_WIDTH = (math.pi * GEAR_DIAMETER) / NUM_TEETH * 0.6
OFFSET_ANGLE = 5.0
CHAMFER_SIZE = 0.8
OVERLAP = 0.5
BASE_RADIUS = GEAR_DIAMETER / 2.0 - TOOTH_HEIGHT

gear = s3d.cylinder("gear", BASE_RADIUS * 2, GEAR_THICKNESS)
tooth = s3d.box("tooth", TOOTH_WIDTH, TOOTH_HEIGHT, GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, BASE_RADIUS - OVERLAP + TOOTH_HEIGHT / 2, start=OFFSET_ANGLE))
s3d.join(gear, teeth)
slot = s3d.box("slot", HUB_SPLIT_WIDTH, HUB_DIAMETER * 1.2, GEAR_THICKNESS + 2.0)
s3d.cut(gear, s3d.at(slot, z=-1.0))
s3d.chamfer(gear, CHAMFER_SIZE, edges="side")