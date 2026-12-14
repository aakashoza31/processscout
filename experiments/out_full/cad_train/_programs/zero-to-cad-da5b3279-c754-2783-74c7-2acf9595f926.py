import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 50
PLATE_THICKNESS = 5
PLATE_EDGE_CHAMFER = 0.8
SOCKET_WIDTH = 30
SOCKET_DEPTH = 20
SOCKET_HEIGHT = 10
SOCKET_ENTRANCE_CHAMFER = 0.5
RIB_WIDTH = 60
RIB_THICKNESS = 8
RIB_HEIGHT = 15

part = s3d.extrude("Support", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS, on=s3d.Frame((0, 0, RIB_HEIGHT)))
s3d.chamfer(part, PLATE_EDGE_CHAMFER, edges="bottom")
socket_tool = s3d.extrude("Socket cutter", s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH), SOCKET_HEIGHT, on=s3d.Frame((0, 0, RIB_HEIGHT + PLATE_THICKNESS - SOCKET_HEIGHT)))
s3d.chamfer(socket_tool, SOCKET_ENTRANCE_CHAMFER, edges="top")
s3d.cut(part, socket_tool)
rib_profile = s3d.poly([(-RIB_WIDTH / 2, -RIB_THICKNESS / 2), (RIB_WIDTH / 2, -RIB_THICKNESS / 2), (-RIB_WIDTH / 2, RIB_THICKNESS / 2)])
rib_object = s3d.extrude("Rib", rib_profile, RIB_HEIGHT)
s3d.join(part, rib_object)