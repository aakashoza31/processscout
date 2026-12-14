import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 30
THICKNESS = 12
LIP_WIDTH = 10
SPLIT_GAP = 2
COUNTERSINK_DIAMETER = 6
COUNTERSINK_DEPTH = 4
COUNTERSINK_ANGLE = 90
CHAMFER_SIZE = 1
TAB_WIDTH = 6
TAB_LENGTH = 14
TAB_HEIGHT = 6

plate = s3d.cylinder("Plate", OUTER_DIAMETER, THICKNESS)
s3d.hole(plate, INNER_DIAMETER, depth=THICKNESS + 2 * CHAMFER_SIZE)
s3d.chamfer(plate, CHAMFER_SIZE, angle=45)
split_cutter = s3d.box("Split cutter", SPLIT_GAP, THICKNESS * 2, THICKNESS + 2 * CHAMFER_SIZE)
split_cutter = s3d.at(split_cutter, x=OUTER_DIAMETER / 2 - LIP_WIDTH / 2)
s3d.cut(plate, split_cutter)
s3d.hole(plate, COUNTERSINK_DIAMETER, on=s3d.ring(6, INNER_DIAMETER / 2 + LIP_WIDTH / 2), depth=THICKNESS + 2 * CHAMFER_SIZE)
tabs = s3d.extrude("Tab", s3d.rect(TAB_WIDTH, TAB_LENGTH), TAB_HEIGHT)
tabs = s3d.at(tabs, z=THICKNESS, on=s3d.ring(4, OUTER_DIAMETER / 2 - LIP_WIDTH / 2, start=45))
s3d.join(plate, tabs)
