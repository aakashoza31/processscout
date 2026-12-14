import sand3d as s3d

BODY_DIAMETER = 80.0
BODY_LENGTH = 60.0
WALL_THICKNESS = 4.0
VENT_WIDTH = 12.0
VENT_HEIGHT = 20.0
FILLET_RADIUS = 1.5
CHAMFER_DIST = 1.0
PORT_DIAMETER = 20.0
PORT_OFFSET = 30.0
MOUNTING_HOLE_DIA = 6.0
MOUNTING_HOLE_SPACING = 30.0
MOUNTING_HOLE_COUNT = 4

body = s3d.tube("ValveBody", BODY_DIAMETER, BODY_DIAMETER - 2 * WALL_THICKNESS, BODY_LENGTH)
s3d.at(body, x=-BODY_LENGTH / 6)
port_center_y = BODY_DIAMETER / 2 - WALL_THICKNESS - PORT_OFFSET
port = s3d.at(s3d.cylinder("SidePort", PORT_DIAMETER, BODY_LENGTH), x=-BODY_LENGTH / 6, y=port_center_y, z=BODY_LENGTH / 2, ry=90)
s3d.join(body, port)
vent = s3d.at(s3d.box("VentCutter", BODY_LENGTH + 2, VENT_WIDTH, VENT_HEIGHT), x=-BODY_LENGTH / 6 + BODY_LENGTH / 2, y=BODY_DIAMETER / 2 - WALL_THICKNESS / 2, z=BODY_LENGTH / 2)
s3d.cut(body, vent)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.chamfer(body, CHAMFER_DIST, edges="all", angle=45)