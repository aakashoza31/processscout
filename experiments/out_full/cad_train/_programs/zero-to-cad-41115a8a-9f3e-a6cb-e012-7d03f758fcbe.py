import sand3d as s3d
import math
GEAR_BASE_RADIUS = 40.0
GEAR_TOOTH_DEPTH = 5.0
GEAR_THICKNESS = 10.0
NUM_TEETH = 12
NUM_ARMS = 6
ARM_WIDTH = 6.0
ARM_LENGTH = 30.0
CENTRAL_HOLE_DIAMETER = 12.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 6.0
SLOT_RADIUS_OFFSET = 2.0
FILLET_RADIUS = 0.5
TOOTH_WIDTH = (2 * math.pi * GEAR_BASE_RADIUS / NUM_TEETH) * 0.6
SLOT_RADIUS = GEAR_BASE_RADIUS - SLOT_DEPTH / 2 - SLOT_RADIUS_OFFSET
gear = s3d.cylinder("gear", 2 * GEAR_BASE_RADIUS, GEAR_THICKNESS)
teeth = s3d.at(s3d.box("tooth", TOOTH_WIDTH, GEAR_TOOTH_DEPTH, GEAR_THICKNESS), on=s3d.ring(NUM_TEETH, GEAR_BASE_RADIUS))
s3d.join(gear, teeth)
arms = s3d.at(s3d.box("arm", ARM_WIDTH, ARM_LENGTH, GEAR_THICKNESS), on=s3d.ring(NUM_ARMS, GEAR_BASE_RADIUS))
s3d.join(gear, arms)
s3d.hole(gear, CENTRAL_HOLE_DIAMETER)
slots = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH, GEAR_THICKNESS * 3), on=s3d.ring(NUM_ARMS * 2, SLOT_RADIUS))
s3d.cut(gear, slots)
s3d.fillet(gear, FILLET_RADIUS, edges="top")