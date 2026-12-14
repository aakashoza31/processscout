import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
RIB_INNER_DIAMETER = 50.0
RIB_OUTER_DIAMETER = 60.0
BASE_THICKNESS = 8.0
RIB_THICKNESS = 12.0
BELT_TOOTH_COUNT = 4
BELT_TOOTH_DEPTH = 3.0
BELT_TOOTH_ANGLE_DEG = 10.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_OFFSET_RADIUS = 10.0
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("pulley", s3d.circle(OUTER_DIAMETER), BASE_THICKNESS)
rib = s3d.extrude("raised rib", s3d.circle(RIB_OUTER_DIAMETER), RIB_THICKNESS - BASE_THICKNESS, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.join(base, rib)
s3d.hole(base, HUB_DIAMETER)
tooth_width = OUTER_DIAMETER / 2.0 * math.radians(BELT_TOOTH_ANGLE_DEG)
tooth = s3d.box("tooth relief", BELT_TOOTH_DEPTH, tooth_width, RIB_THICKNESS)
tooth = s3d.at(tooth, x=OUTER_DIAMETER / 2.0 - BELT_TOOTH_DEPTH / 2.0)
tools = s3d.at(tooth, on=s3d.ring(BELT_TOOTH_COUNT, 0))
s3d.cut(base, tools)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="cut")