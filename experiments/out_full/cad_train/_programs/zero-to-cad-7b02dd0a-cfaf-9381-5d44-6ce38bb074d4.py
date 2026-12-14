import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
LENGTH = 70.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 10.0
BORE_DIAMETER = 8.0
COUNTERBORE_DIAMETER = 14.0
COUNTERBORE_DEPTH = 8.0
PIVOT_ARM_LENGTH = 20.0
PIVOT_ARM_WIDTH = 15.0
PIVOT_ARM_THICKNESS = 6.0
PIVOT_OVERLAP = 1.0
CHAMFER_DIST = 0.8

outer = s3d.cylinder("parametric_part", OUTER_DIAMETER, LENGTH)
inner = s3d.cylinder("inner_tool", INNER_DIAMETER, LENGTH + 2 * CHAMFER_DIST)
s3d.cut(outer, inner)
rib = s3d.cylinder("internal_rib", INNER_DIAMETER + 2 * RIB_HEIGHT, RIB_WIDTH)
rib = s3d.at(rib, z=(LENGTH - RIB_WIDTH) / 2)
s3d.join(outer, rib)
s3d.hole(outer, BORE_DIAMETER, depth=LENGTH + 2 * CHAMFER_DIST)
s3d.hole(outer, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=outer.face("top"))
pivot_center_x = OUTER_DIAMETER / 2 - PIVOT_ARM_WIDTH / 2 + PIVOT_OVERLAP
pivot = s3d.box("pivot_arm", PIVOT_ARM_WIDTH, PIVOT_ARM_THICKNESS, PIVOT_ARM_LENGTH)
pivot = s3d.at(pivot, x=pivot_center_x, z=LENGTH / 2)
s3d.join(outer, pivot)
s3d.chamfer(outer, CHAMFER_DIST, angle=30)
