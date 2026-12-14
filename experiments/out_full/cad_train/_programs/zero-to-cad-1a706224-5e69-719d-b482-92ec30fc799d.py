import sand3d as s3d
import math

ARM_LENGTH = 70.0
ARM_BASE_WIDTH = 30.0
ARM_THICKNESS = 10.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
NUM_HOLE_ROWS = 3
CHAMFER_ANGLE_DEG = 20.0
CHAMFER_DIST = ARM_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
RIB_THICKNESS = 2.0
RIB_WIDTH = ARM_BASE_WIDTH * 0.2
TAB_WIDTH = 6.0
TAB_HEIGHT = 10.0
Y_SHIFT = ARM_LENGTH / 4
X_SHIFT = TAB_WIDTH / 2

base = s3d.extrude("Base", s3d.poly([(-ARM_BASE_WIDTH / 2 - X_SHIFT, -Y_SHIFT), (ARM_BASE_WIDTH / 2 - X_SHIFT, -Y_SHIFT), (-X_SHIFT, ARM_LENGTH - Y_SHIFT)]), ARM_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="top")

def rib(x):
    return s3d.at(s3d.box("Rib", RIB_WIDTH, ARM_LENGTH, ARM_THICKNESS), x=x-X_SHIFT, y=-Y_SHIFT)

right_rib = rib(ARM_BASE_WIDTH / 2 - RIB_WIDTH / 2)
left_rib = rib(-(ARM_BASE_WIDTH / 2 - RIB_WIDTH / 2))
tab = s3d.at(s3d.box("MountTab", TAB_WIDTH, TAB_HEIGHT, ARM_THICKNESS), x=ARM_BASE_WIDTH / 2 + TAB_WIDTH / 2-X_SHIFT, y=ARM_LENGTH / 2 - Y_SHIFT)
s3d.join(base, right_rib, left_rib, tab)
# Hole centres follow the source row rule: rows at 6, 18, and 30 mm, with the source's floored column counts and left offset, after centring the bounding box.
HOLE_CENTRES = [(-10.71, -11.5), (1.29, -11.5), (-8.14, 0.5), (-5.57, 12.5)]
s3d.hole(base, HOLE_DIAMETER, on=HOLE_CENTRES)