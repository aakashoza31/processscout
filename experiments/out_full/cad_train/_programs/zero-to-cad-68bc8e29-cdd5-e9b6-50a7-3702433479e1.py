import sand3d as s3d

BODY_LENGTH = 80
BODY_DIAMETER = 40
WALL_THICKNESS = 4
CENTRAL_BORE_DIA = 20
RIB_WIDTH = 8
RIB_HEIGHT = 6
RIB_COUNT = 6
CHAMFER = 1
PORT_DIA = 12
PORT_OFFSET = 15
PORT_LENGTH = 20
BEARING_HOLE_DIA = 10
BEARING_HOLE_DEPTH = 15

body = s3d.cylinder("Body", BODY_DIAMETER, BODY_LENGTH)
cavity = s3d.cylinder("Cavity", BODY_DIAMETER - 2 * WALL_THICKNESS, BODY_LENGTH - 2 * WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, CENTRAL_BORE_DIA)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, BODY_LENGTH), on=s3d.ring(RIB_COUNT, BODY_DIAMETER / 2 + RIB_HEIGHT / 2))
s3d.join(body, ribs)
port = s3d.at(s3d.cylinder("Port cutter", PORT_DIA, PORT_LENGTH + 2), x=BODY_DIAMETER / 2 + RIB_HEIGHT - PORT_LENGTH / 2 + 1, y=PORT_OFFSET, z=BODY_LENGTH / 2, ry=90)
s3d.cut(body, port)
s3d.chamfer(body, CHAMFER, edges="top")