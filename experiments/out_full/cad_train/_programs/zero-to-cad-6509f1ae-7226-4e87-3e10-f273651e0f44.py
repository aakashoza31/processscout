import sand3d as s3d

BODY_OUTER_DIAMETER = 60.0
BODY_LENGTH = 80.0
WALL_THICKNESS = 3.0
PORT_DIAMETER = 20.0
PORT_OFFSET = 15.0
FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 5.0

body = s3d.cylinder("body", BODY_OUTER_DIAMETER, BODY_LENGTH)
flange = s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
s3d.join(body, flange)
cavity = s3d.at(s3d.cylinder("cavity tool", BODY_OUTER_DIAMETER - 2 * WALL_THICKNESS, BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
port = s3d.at(s3d.cylinder("port tool", PORT_DIAMETER, BODY_OUTER_DIAMETER), z=PORT_OFFSET, rx=90)
s3d.cut(body, port)