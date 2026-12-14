import sand3d as s3d
import math
GEAR_PITCH_RADIUS = 30.0
TOOTH_DEPTH = 5.0
GEAR_HEIGHT = 15.0
NUM_TEETH = 30
BEARING_RADIUS = 15.0
BEARING_DEPTH = 5.0
CHAMFER_DISTANCE = 0.5
BLANK_RADIUS = GEAR_PITCH_RADIUS + TOOTH_DEPTH
CIRCUMFERENCE = 2 * math.pi * GEAR_PITCH_RADIUS
TOOTH_WIDTH = 0.6 * CIRCUMFERENCE / NUM_TEETH
gear = s3d.cylinder("Gear", BLANK_RADIUS * 2, GEAR_HEIGHT)
tooth = s3d.extrude("Tooth", s3d.rect(TOOTH_WIDTH, GEAR_HEIGHT), GEAR_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, BLANK_RADIUS - TOOTH_DEPTH / 2))
s3d.join(gear, teeth)
s3d.hole(gear, (BEARING_RADIUS - CHAMFER_DISTANCE) * 2, depth=BEARING_DEPTH, on=gear.face("top"), csk=(BEARING_RADIUS * 2, 90))
s3d.chamfer(gear, CHAMFER_DISTANCE, edges="top")