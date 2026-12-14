import sand3d as s3d
BASE_RADIUS = 20.0
WALL_THICKNESS = 5.0
SOCKET_HEIGHT = 40.0
LIP_THICKNESS = 3.0
LIP_HEIGHT = 8.0
POCKET_RADIAL = 1.5
POCKET_AXIAL = 2.0
POCKET_DEPTH = 10.0
PILOT_HOLE_DIA = 4.0
CHAMFER_DIST = 1.0
lower = s3d.cylinder("Lower socket", BASE_RADIUS * 2, SOCKET_HEIGHT - LIP_HEIGHT)
shoulder = s3d.at(s3d.cylinder("Shoulder", (BASE_RADIUS + WALL_THICKNESS) * 2, LIP_HEIGHT), z=SOCKET_HEIGHT - LIP_HEIGHT)
lip = s3d.at(s3d.cylinder("Lip", (BASE_RADIUS + WALL_THICKNESS + LIP_THICKNESS) * 2, LIP_HEIGHT), z=SOCKET_HEIGHT)
socket = s3d.join(lower, shoulder, lip)
pocket_tool = s3d.at(s3d.box("Pocket tool", POCKET_RADIAL * 2, POCKET_DEPTH, POCKET_DEPTH), x=BASE_RADIUS - POCKET_RADIAL - 0.1, y=POCKET_AXIAL + POCKET_DEPTH / 2, z=POCKET_DEPTH / 2)
s3d.cut(socket, pocket_tool)
s3d.hole(socket, PILOT_HOLE_DIA)
s3d.chamfer(socket, CHAMFER_DIST)