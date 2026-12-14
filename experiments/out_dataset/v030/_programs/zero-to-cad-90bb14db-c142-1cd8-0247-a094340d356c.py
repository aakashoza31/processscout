import sand3d as s3d
import math

GEAR_DIAMETER = 80.0
GEAR_THICKNESS = 15.0
NUM_TEETH = 24
TOOTH_HEIGHT = 8.0
TOOTH_OVERLAP = 0.5
TOOTH_WIDTH_RATIO = 0.6
BORE_DIAMETER = 20.0
FLAT_SPOT_ANGLE = 30.0
FLAT_SPOT_DEPTH = 5.0
CHAMFER_SIZE = 1.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 6.0
KEYWAY_LENGTH = 30.0
PIN_DIAMETER = 6.0

gear_radius = GEAR_DIAMETER / 2
pitch = 2 * math.pi * gear_radius / NUM_TEETH
tooth_width = pitch * TOOTH_WIDTH_RATIO
tooth_total_height = TOOTH_HEIGHT + TOOTH_OVERLAP
flat_spot_width = 2 * gear_radius * math.sin(math.radians(FLAT_SPOT_ANGLE) / 2)
tooth_center_radius = gear_radius + TOOTH_HEIGHT / 2
flat_center_radius = gear_radius + TOOTH_HEIGHT / 2

gear = s3d.cylinder("gear", GEAR_DIAMETER, GEAR_THICKNESS)
tooth = s3d.box("tooth", tooth_total_height, tooth_width, GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, tooth_center_radius))
s3d.join(gear, teeth)
s3d.hole(gear, BORE_DIAMETER)
keyway = s3d.at(s3d.box("keyway", KEYWAY_LENGTH, KEYWAY_WIDTH, GEAR_THICKNESS * 2), x=gear_radius / 2, z=0)
s3d.cut(gear, keyway)
flat_tool = s3d.at(s3d.box("flat spot cutter", FLAT_SPOT_DEPTH, flat_spot_width, FLAT_SPOT_DEPTH + CHAMFER_SIZE), x=flat_center_radius, z=GEAR_THICKNESS - FLAT_SPOT_DEPTH - CHAMFER_SIZE / 2)
s3d.cut(gear, flat_tool)
pin = s3d.at(s3d.cylinder("pin cutter", PIN_DIAMETER, FLAT_SPOT_DEPTH + CHAMFER_SIZE), x=flat_center_radius, z=GEAR_THICKNESS - FLAT_SPOT_DEPTH - CHAMFER_SIZE / 2)
s3d.cut(gear, pin)
s3d.chamfer(gear, CHAMFER_SIZE, angle=80)
