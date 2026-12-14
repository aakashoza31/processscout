import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
THICKNESS = 10.0
PERIPHERAL_CUTOUT_WIDTH = 20.0
PERIPHERAL_CUTOUT_HEIGHT = 8.0
PERIPHERAL_CUTOUT_DEPTH = 10.0
THROUGH_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 1.0

plate = s3d.extrude("result", s3d.circle(OUTER_DIAMETER), THICKNESS)
notch_inner_x = OUTER_DIAMETER / 2 - PERIPHERAL_CUTOUT_DEPTH / 2 - PERIPHERAL_CUTOUT_WIDTH / 2
notch_outer_x = OUTER_DIAMETER / 2 - PERIPHERAL_CUTOUT_DEPTH / 2 + PERIPHERAL_CUTOUT_WIDTH / 2
notch_outer_extension = OUTER_DIAMETER / 2 + THICKNESS + CHAMFER_SIZE * 2
notch_half_width = PERIPHERAL_CUTOUT_WIDTH / 2
notch_half_height = PERIPHERAL_CUTOUT_HEIGHT / 2
notch = s3d.extrude("notch", s3d.poly([
    (notch_inner_x, -notch_half_height + CHAMFER_SIZE),
    (notch_inner_x + CHAMFER_SIZE, -notch_half_height),
    (notch_outer_x, -notch_half_height),
    (notch_outer_extension, -notch_half_height),
    (notch_outer_extension, notch_half_height),
    (notch_outer_x, notch_half_height),
    (notch_inner_x + CHAMFER_SIZE, notch_half_height),
    (notch_inner_x, notch_half_height - CHAMFER_SIZE),
]), THICKNESS + CHAMFER_SIZE * 2)
s3d.cut(plate, notch)
s3d.hole(plate, THROUGH_HOLE_DIAMETER)
s3d.chamfer(plate, CHAMFER_SIZE, angle=80)
