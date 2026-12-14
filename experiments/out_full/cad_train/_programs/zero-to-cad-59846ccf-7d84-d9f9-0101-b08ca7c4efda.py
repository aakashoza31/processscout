import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
PIVOT_HOLE_DIAMETER = 5.0
INNER_RADIUS = 4.0
FILLET_RADIUS = 1.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 2.5
GROOVE_TURNS = 2.5
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_DEPTH = 3.0
RIB_SPACING = 12.0
CHAMFER_SIZE = 0.5

arm = s3d.box("Arm", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH)
cyl_center_x = ARM_WIDTH / 2 - INNER_RADIUS - 2.0
s3d.hole(arm, INNER_RADIUS * 2, on=(cyl_center_x, 0))
s3d.hole(arm, PIVOT_HOLE_DIAMETER)
rib_count = int((ARM_LENGTH - RIB_SPACING) // RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(1, rib_count, 0, RIB_SPACING).move(y=ARM_THICKNESS / 2 - RIB_DEPTH / 2, z=RIB_SPACING))
s3d.cut(arm, ribs)
groove_offset_x = cyl_center_x - INNER_RADIUS + GROOVE_DEPTH / 2
groove = s3d.extrude("twisted groove", s3d.rect(GROOVE_WIDTH, GROOVE_DEPTH), ARM_LENGTH, twist=360 * GROOVE_TURNS, on=s3d.Frame((groove_offset_x, 0, 0)))
s3d.cut(arm, groove)