import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
LENGTH = 100.0
WALL_THICKNESS = 5.0
PIN_RADIUS = 5.0
RIB_WIDTH = 6.0
RIB_DEPTH = 10.0
CHAMFER_DISTANCE = 1.0

OUTER_DIAMETER = 2 * HEX_FLAT_TO_FLAT / math.sqrt(3)
INNER_FLAT_TO_FLAT = HEX_FLAT_TO_FLAT - 2 * WALL_THICKNESS * math.sqrt(3)
INNER_DIAMETER = 2 * INNER_FLAT_TO_FLAT / math.sqrt(3)
OUTER_RADIUS = HEX_FLAT_TO_FLAT / math.sqrt(3)
RIB_OFFSET = OUTER_RADIUS - WALL_THICKNESS - RIB_DEPTH / 2

arm = s3d.extrude("hex shell", s3d.polygon(6, OUTER_DIAMETER), LENGTH)
inner = s3d.extrude("inner hex cutter", s3d.polygon(6, INNER_DIAMETER), LENGTH)
s3d.cut(arm, inner)
s3d.chamfer(arm, CHAMFER_DISTANCE, edges="top bottom")
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, LENGTH)
ribs = s3d.at(rib, on=s3d.ring(6, RIB_OFFSET))
s3d.join(arm, ribs)