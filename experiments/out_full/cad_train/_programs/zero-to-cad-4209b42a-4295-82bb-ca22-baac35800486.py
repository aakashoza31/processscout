import sand3d as s3d

BASE_WIDTH = 70.0
BASE_HEIGHT = 40.0
LEG_WIDTH = 30.0
LEG_HEIGHT = 25.0
LEG_LENGTH = 60.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 12.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 15.0
CHAMFER_LEN = 2.0

body = s3d.loft("MainBody", s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT), z=0), s3d.at(s3d.rect(LEG_WIDTH, LEG_HEIGHT), z=LEG_LENGTH))
s3d.chamfer(body, CHAMFER_LEN)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=body.face("end"))
