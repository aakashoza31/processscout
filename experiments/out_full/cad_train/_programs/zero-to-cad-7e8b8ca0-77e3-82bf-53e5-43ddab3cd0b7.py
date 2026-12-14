import sand3d as s3d
import math

BASE_RADIUS = 40.0
TOOTH_HEIGHT = 5.0
GEAR_THICKNESS = 10.0
NUM_TEETH = 28
FLANGE_WIDTH = 30.0
FLANGE_HEIGHT = 15.0
FLANGE_THICKNESS = 10.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 10.0

pitch = 2 * math.pi * BASE_RADIUS / NUM_TEETH
tooth_width = pitch * 0.6
gear = s3d.cylinder("gear", 2 * BASE_RADIUS, GEAR_THICKNESS)
tooth = s3d.box("tooth", tooth_width, TOOTH_HEIGHT, GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, BASE_RADIUS + TOOTH_HEIGHT / 2))
s3d.join(gear, teeth)
flange = s3d.at(s3d.box("flange", FLANGE_WIDTH, FLANGE_HEIGHT, FLANGE_THICKNESS), z=GEAR_THICKNESS)
s3d.join(gear, flange)
slot_center_x = FLANGE_WIDTH / 2 - SLOT_WIDTH / 2
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_HEIGHT, FLANGE_THICKNESS + GEAR_THICKNESS), x=slot_center_x, z=GEAR_THICKNESS)
s3d.cut(gear, slot)