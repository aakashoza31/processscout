import sand3d as s3d
import math

HORIZONTAL_LENGTH = 80.0
VERTICAL_LENGTH = 60.0
ARM_DEPTH = 20.0
MATERIAL_THICKNESS = 6.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 4.0
HOLE_COUNT = 6
HOLE_DIAMETER = 3.5
EDGE_CLEARANCE = 8.0
CHAMFER = 0.8

hole_spacing = (HORIZONTAL_LENGTH - 2 * EDGE_CLEARANCE) / (HOLE_COUNT - 1)
notch_center_x = HORIZONTAL_LENGTH * 0.6
notch_center_y = ARM_DEPTH / 2

profile = s3d.poly([
    (CHAMFER, 0), (HORIZONTAL_LENGTH - CHAMFER, 0),
    (HORIZONTAL_LENGTH, CHAMFER), (HORIZONTAL_LENGTH, ARM_DEPTH - CHAMFER),
    (HORIZONTAL_LENGTH - CHAMFER, ARM_DEPTH), (ARM_DEPTH + CHAMFER, ARM_DEPTH),
    (ARM_DEPTH, ARM_DEPTH + CHAMFER), (ARM_DEPTH, VERTICAL_LENGTH - CHAMFER),
    (ARM_DEPTH - CHAMFER, VERTICAL_LENGTH), (CHAMFER, VERTICAL_LENGTH),
    (0, VERTICAL_LENGTH - CHAMFER), (0, CHAMFER)
])
part = s3d.extrude("LBracket", profile, MATERIAL_THICKNESS)
notch = s3d.poly([
    (notch_center_x - NOTCH_WIDTH / 2 + CHAMFER, notch_center_y - NOTCH_DEPTH / 2),
    (notch_center_x + NOTCH_WIDTH / 2 - CHAMFER, notch_center_y - NOTCH_DEPTH / 2),
    (notch_center_x + NOTCH_WIDTH / 2, notch_center_y - NOTCH_DEPTH / 2 + CHAMFER),
    (notch_center_x + NOTCH_WIDTH / 2, notch_center_y + NOTCH_DEPTH / 2 - CHAMFER),
    (notch_center_x + NOTCH_WIDTH / 2 - CHAMFER, notch_center_y + NOTCH_DEPTH / 2),
    (notch_center_x - NOTCH_WIDTH / 2 + CHAMFER, notch_center_y + NOTCH_DEPTH / 2),
    (notch_center_x - NOTCH_WIDTH / 2, notch_center_y + NOTCH_DEPTH / 2 - CHAMFER),
    (notch_center_x - NOTCH_WIDTH / 2, notch_center_y - NOTCH_DEPTH / 2 + CHAMFER)
])
cutter = s3d.at(s3d.extrude("notch cutter", notch, MATERIAL_THICKNESS - 0.5 + CHAMFER), z=0.5)
s3d.cut(part, cutter)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, hole_spacing).move(x=EDGE_CLEARANCE, y=notch_center_y))