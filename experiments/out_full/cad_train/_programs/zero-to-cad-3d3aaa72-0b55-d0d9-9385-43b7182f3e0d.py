import sand3d as s3d
import math

OUTER_DIAMETER = 90.0
INNER_DIAMETER = 40.0
GEAR_THICKNESS = 12.0
TOOTH_COUNT = 30
TOOTH_HEIGHT = 6.0
BORE_DIAMETER = 12.0
SPLIT_GAP = 1.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0

gear = s3d.cylinder("SplittedGear", OUTER_DIAMETER, GEAR_THICKNESS)
s3d.hole(gear, BORE_DIAMETER)
s3d.cut(gear, s3d.at(s3d.box("split", OUTER_DIAMETER + 10, SPLIT_GAP, GEAR_THICKNESS + 2), z=-(GEAR_THICKNESS + 2) / 2))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, GEAR_THICKNESS / 2), x=INNER_DIAMETER / 2 + RIB_HEIGHT / 2, z=0)
s3d.join(gear, rib)
s3d.chamfer(gear, CHAMFER_SIZE, edges="top")