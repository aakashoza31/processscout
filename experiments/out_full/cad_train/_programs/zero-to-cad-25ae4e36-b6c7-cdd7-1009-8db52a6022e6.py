import sand3d as s3d
import math
GEAR_OUTER_DIAMETER = 80.0
GEAR_INNER_DIAMETER = 30.0
GEAR_THICKNESS = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
TOOTH_COUNT = 20
TOOTH_DEPTH = 6.0
CHAMFER_DISTANCE = 0.5
base = s3d.extrude("gear", s3d.circle(GEAR_OUTER_DIAMETER), GEAR_THICKNESS)
s3d.hole(base, GEAR_INNER_DIAMETER)
rib = s3d.extrude("outer rib", s3d.circle(GEAR_OUTER_DIAMETER + 2 * RIB_WIDTH), RIB_HEIGHT, on=s3d.Frame((0, 0, GEAR_THICKNESS - RIB_HEIGHT)))
s3d.hole(rib, GEAR_OUTER_DIAMETER)
s3d.join(base, rib)
slot = s3d.box("tooth slot", 2 * (GEAR_OUTER_DIAMETER / 2 - TOOTH_DEPTH) * math.sin(math.radians(360 / TOOTH_COUNT) / 2), TOOTH_DEPTH, GEAR_THICKNESS + 2 * CHAMFER_DISTANCE)
slots = s3d.at(slot, on=s3d.ring(TOOTH_COUNT, GEAR_OUTER_DIAMETER / 2 - TOOTH_DEPTH / 2), z=-CHAMFER_DISTANCE)
s3d.cut(base, slots)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=1)