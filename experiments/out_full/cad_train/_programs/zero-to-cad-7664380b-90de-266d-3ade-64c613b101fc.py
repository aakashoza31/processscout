import sand3d as s3d
import math

GEAR_OUTER_RADIUS = 40.0
GEAR_WIDTH = 15.0
SHAFT_RADIUS = 12.0
FILLET_RADIUS = 1.5
EXTENSION_LEN = 4.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 5.0
GROOVE_POSITION = 4.0
HOLE_RADIUS = 3.0
HOLE_CIRCLE_RADIUS = 25.0
NUM_HOLES = 4

gear = s3d.cylinder("Gear", GEAR_OUTER_RADIUS * 2, GEAR_WIDTH)
s3d.hole(gear, SHAFT_RADIUS * 2)
shaft = s3d.cylinder("Shaft extension", SHAFT_RADIUS * 2, EXTENSION_LEN)
shaft = s3d.at(shaft, z=GEAR_WIDTH - EXTENSION_LEN)
s3d.fillet(shaft, FILLET_RADIUS, edges="top")
s3d.join(gear, shaft)
groove = s3d.cylinder("Groove cutter", GROOVE_DEPTH * 2, GROOVE_WIDTH)
groove = s3d.at(groove, x=GEAR_OUTER_RADIUS - GROOVE_DEPTH / 2, z=GEAR_WIDTH - GROOVE_POSITION - GROOVE_WIDTH / 2)
s3d.cut(gear, groove)
s3d.hole(gear, HOLE_RADIUS * 2, depth=GEAR_WIDTH + EXTENSION_LEN, on=s3d.ring(NUM_HOLES, HOLE_CIRCLE_RADIUS))