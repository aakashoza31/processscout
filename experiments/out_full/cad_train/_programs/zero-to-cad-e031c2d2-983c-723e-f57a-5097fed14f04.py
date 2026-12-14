import sand3d as s3d

INNER_DIAMETER = 30.0
OUTER_DIAMETER = 70.0
COLLAR_WIDTH = 20.0
SET_SCREW_DIAMETER = 6.0
KNURL_HEIGHT = 2.0
KNURL_THICKNESS = 5.0
KNURL_SPACING_ANGLE = 30.0
CHAMFER_SIZE = 0.5

collar = s3d.tube("collar", OUTER_DIAMETER, INNER_DIAMETER, COLLAR_WIDTH)
notch = s3d.box("knurl_cutter", COLLAR_WIDTH, KNURL_HEIGHT, KNURL_THICKNESS)
notch = s3d.at(notch, x=OUTER_DIAMETER / 2 - KNURL_HEIGHT / 2 + COLLAR_WIDTH / 2, y=KNURL_HEIGHT / 2)
notches = s3d.at(notch, on=s3d.ring(12, 0))
s3d.cut(collar, notches)
s3d.hole(collar, SET_SCREW_DIAMETER, on=s3d.ring(3, OUTER_DIAMETER / 2 - (OUTER_DIAMETER - INNER_DIAMETER) / 4))
s3d.chamfer(collar, CHAMFER_SIZE, edges="top")