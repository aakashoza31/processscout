import sand3d as s3d

ARM_WIDTH = 12.0
HORIZ_LEN = 60.0
VERT_LEN = 70.0
THICKNESS = 8.0
CHAMFER_DISTANCE = 1.5
HOLE_DIAMETER = 4.0
NOTCH_WIDTH = 5.0
NOTCH_HEIGHT = 10.0

bracket = s3d.extrude("LBracket", s3d.poly([(-ARM_WIDTH, 0), (-ARM_WIDTH, VERT_LEN), (0, VERT_LEN), (0, HORIZ_LEN), (ARM_WIDTH, HORIZ_LEN), (ARM_WIDTH, 0)]), THICKNESS)
bracket = s3d.cut(bracket, s3d.at(s3d.box("Notch", NOTCH_WIDTH, NOTCH_HEIGHT, THICKNESS), x=-ARM_WIDTH / 2, y=VERT_LEN / 2))
s3d.hole(bracket, HOLE_DIAMETER, on=(ARM_WIDTH / 2, HORIZ_LEN / 2))
s3d.chamfer(bracket, CHAMFER_DISTANCE, angle=30)
s3d.transform(bracket, x=-ARM_WIDTH / 2, y=-VERT_LEN / 2)