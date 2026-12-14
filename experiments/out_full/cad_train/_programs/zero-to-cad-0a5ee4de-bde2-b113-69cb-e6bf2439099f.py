import sand3d as s3d
HEX_DIAMETER = 60.0
BODY_HEIGHT = 80.0
OVAL_WIDTH = 50.0
OVAL_HEIGHT = 30.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 8.0
GROOVE_ANGLE_STEP = 45.0
CHAMFER_SIZE = 1.0
body = s3d.loft("HexToOvalLoft", s3d.at(s3d.polygon(6, HEX_DIAMETER), z=0, rz=30), s3d.at(s3d.ellipse(OVAL_WIDTH * 2, OVAL_HEIGHT * 2), z=BODY_HEIGHT))
cutter = s3d.at(s3d.box("GrooveCutter", GROOVE_WIDTH, GROOVE_DEPTH, BODY_HEIGHT * 1.2), x=HEX_DIAMETER / 2 + GROOVE_WIDTH / 2)
s3d.cut(body, s3d.at(cutter, on=s3d.ring(8, 0, start=0)))