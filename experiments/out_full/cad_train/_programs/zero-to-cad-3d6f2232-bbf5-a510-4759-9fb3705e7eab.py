import sand3d as s3d
PANEL_WIDTH = 80.0
PANEL_DEPTH = 60.0
PANEL_THICKNESS = 4.0
EDGE_CHAMFER = 0.8
TAB_WIDTH = 30.0
TAB_LENGTH = 15.0
SOCKET_WIDTH = 22.0
SOCKET_HEIGHT = 12.0
SOCKET_DEPTH = 8.0
RIB_THICKNESS = 2.0
RIB_PROTRUSION = 2.0
plate = s3d.extrude("Panel", s3d.poly([(-40,-37.5),(40,-37.5),(40,22.5),(15,22.5),(15,37.5),(-15,37.5),(-15,22.5),(-40,22.5)], chamfer=EDGE_CHAMFER), PANEL_THICKNESS)
plate = s3d.at(plate, z=RIB_PROTRUSION/2)
socket = s3d.box("Socket cutter", SOCKET_WIDTH, SOCKET_DEPTH + 0.01, SOCKET_HEIGHT)
socket = s3d.at(socket, x=0, y=37.5-(SOCKET_DEPTH+0.01)/2, z=RIB_PROTRUSION/2+PANEL_THICKNESS/2+TAB_LENGTH/2-SOCKET_HEIGHT/2)
s3d.cut(plate, socket)
rib_x = s3d.box("Horizontal rib", PANEL_WIDTH, RIB_THICKNESS, RIB_PROTRUSION)
rib_x = s3d.at(rib_x, x=0, y=0, z=0)
rib_y = s3d.box("Vertical rib", RIB_THICKNESS, PANEL_DEPTH, RIB_PROTRUSION)
rib_y = s3d.at(rib_y, x=0, y=0, z=0)
s3d.join(plate, rib_x, rib_y)