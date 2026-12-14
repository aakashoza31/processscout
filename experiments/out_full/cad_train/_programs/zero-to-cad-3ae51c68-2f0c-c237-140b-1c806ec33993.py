import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
GEAR_THICKNESS = 10.0
NUM_TEETH = 24
TOOTH_WIDTH = (2 * math.pi * (INNER_DIAMETER / 2) / NUM_TEETH) * 0.6
TOOTH_DEPTH = 5.0
GROOVE_OUTER_RADIUS = (INNER_DIAMETER / 2) + 3.0
GROOVE_INNER_RADIUS = (INNER_DIAMETER / 2) + 1.0
GROOVE_DEPTH = 2.0
CHAMFER_DISTANCE = 0.5

outer = s3d.tube("gear blank", OUTER_DIAMETER, INNER_DIAMETER, GEAR_THICKNESS)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
groove = s3d.tube("groove cutter", 2 * GROOVE_OUTER_RADIUS, 2 * GROOVE_INNER_RADIUS, GROOVE_DEPTH + CHAMFER_DISTANCE)
groove = s3d.at(groove, z=GEAR_THICKNESS - GROOVE_DEPTH)
s3d.cut(outer, groove)
slot = s3d.box("tooth slot cutter", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_THICKNESS + 2 * CHAMFER_DISTANCE)
slots = s3d.at(slot, on=s3d.ring(NUM_TEETH, INNER_DIAMETER / 2 + TOOTH_DEPTH / 2))
s3d.cut(outer, slots)