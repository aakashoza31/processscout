import sand3d as s3d

SHAFT_DIAMETER = 15.0
SHAFT_LENGTH = 30.0
HEAD_OVAL_WIDTH = 35.0
HEAD_OVAL_HEIGHT = 25.0
HEAD_LENGTH = 20.0
CBORE_DIAMETER = 6.0
CBORE_DEPTH = 5.0
CBORE_COUNTERBORE_DIAMETER = 12.0
CBORE_COUNTERBORE_DEPTH = 2.0
CHAMFER_SIZE = 1.0

shaft = s3d.cylinder("shaft", SHAFT_DIAMETER, SHAFT_LENGTH)
head = s3d.extrude("head", s3d.ellipse(HEAD_OVAL_WIDTH, HEAD_OVAL_HEIGHT), HEAD_LENGTH)
s3d.at(head, z=SHAFT_LENGTH)
# Transition from the circular shaft to the oval head via a loft.
transition = s3d.loft("transition",
    s3d.at(s3d.circle(SHAFT_DIAMETER), z=0),
    s3d.at(s3d.ellipse(HEAD_OVAL_WIDTH, HEAD_OVAL_HEIGHT), z=SHAFT_LENGTH))
pin = s3d.join(shaft, transition, head)
s3d.chamfer(pin, CHAMFER_SIZE, edges="top")
s3d.hole(pin, CBORE_DIAMETER, depth=CBORE_DEPTH, cbore=(CBORE_COUNTERBORE_DIAMETER, CBORE_COUNTERBORE_DEPTH), on=(0, 0, SHAFT_LENGTH + HEAD_LENGTH))