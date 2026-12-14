import sand3d as s3d
import math

GEAR_OUTER_RADIUS = 40.0
GEAR_BASE_THICKNESS = 10.0
TOOTH_HEIGHT = 5.0
NUM_TEETH = 20
BORE_DIAMETER = 8.0
BEARING_PAD_RADIUS = 20.0
BEARING_PAD_HEIGHT = 2.0
INNER_PAD_RADIUS = 15.0
INNER_PAD_HEIGHT = 3.0
CHAMFER_DISTANCE = 0.5
BASE_RADIUS = GEAR_OUTER_RADIUS - TOOTH_HEIGHT
TOOTH_WIDTH = (2 * math.pi * BASE_RADIUS) / NUM_TEETH * 0.5

gear = s3d.cylinder("gear", 2 * BASE_RADIUS, GEAR_BASE_THICKNESS)
s3d.at(gear, z=INNER_PAD_HEIGHT)
teeth = s3d.at(s3d.box("tooth", TOOTH_WIDTH, TOOTH_HEIGHT, GEAR_BASE_THICKNESS), z=INNER_PAD_HEIGHT, on=s3d.ring(NUM_TEETH, BASE_RADIUS + TOOTH_HEIGHT / 2 - 0.1))
s3d.join(gear, teeth)
bearing_pad = s3d.at(s3d.cylinder("bearing pad", 2 * BEARING_PAD_RADIUS, BEARING_PAD_HEIGHT), z=INNER_PAD_HEIGHT + GEAR_BASE_THICKNESS)
s3d.join(gear, bearing_pad)
inner_pad = s3d.cylinder("inner pad", 2 * INNER_PAD_RADIUS, INNER_PAD_HEIGHT)
s3d.join(gear, inner_pad)
s3d.hole(gear, BORE_DIAMETER, depth=INNER_PAD_HEIGHT + GEAR_BASE_THICKNESS + BEARING_PAD_HEIGHT, on=s3d.Frame((0, 0, 0)))
s3d.chamfer(gear, CHAMFER_DISTANCE, edges="side")