import sand3d as s3d

BODY_LENGTH = 80.0
BODY_RADIUS = 20.0
CHAMBER_LENGTH = 40.0
CHAMBER_RADIUS = 10.0
PORT_DIAMETER = 12.0
PORT_LENGTH = 30.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_LENGTH = BODY_LENGTH
CHAMFER_DIST = 1.0
RIB_OFFSET = BODY_RADIUS - RIB_HEIGHT / 2 - RIB_WIDTH / 2 - 0.5

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_LENGTH)
chamber = s3d.at(s3d.cylinder("Chamber cutter", CHAMBER_RADIUS * 2, CHAMBER_LENGTH), z=(BODY_LENGTH - CHAMBER_LENGTH) / 2)
s3d.cut(body, chamber)
port = s3d.at(s3d.cylinder("Port cutter", PORT_DIAMETER, BODY_RADIUS * 2), x=0, z=BODY_LENGTH / 2, ry=90)
s3d.cut(body, port)