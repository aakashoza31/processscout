import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
RIM_WIDTH = 3.0
RIM_HEIGHT = 3.0
RIM_TOP_CHAMFER = 0.3
SLOT_WIDTH = 2.0
SLOT_LENGTH = 12.0
SLOT_PITCH = 6.0
SLOT_EDGE_MARGIN = 5.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_CLEARANCE = 1.0
SOCKET_RECESS_DEPTH = PLATE_THICKNESS - SOCKET_CLEARANCE
BOOLEAN_MARGIN = PLATE_THICKNESS + RIM_HEIGHT + SOCKET_RECESS_DEPTH

plate = s3d.at(s3d.box("cover", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS), x=-7.5)
left_rim = s3d.at(s3d.box("rim_left", RIM_WIDTH, PLATE_DEPTH + 2 * RIM_WIDTH, RIM_HEIGHT), x=-9, z=0)
right_rim = s3d.at(s3d.box("rim_right", RIM_WIDTH, PLATE_DEPTH + 2 * RIM_WIDTH, RIM_HEIGHT), x=34, z=0)
front_rim = s3d.at(s3d.box("rim_front", PLATE_WIDTH, RIM_WIDTH, RIM_HEIGHT), x=-7.5, y=-31.5, z=0)
back_rim = s3d.at(s3d.box("rim_back", PLATE_WIDTH, RIM_WIDTH, RIM_HEIGHT), x=-7.5, y=31.5, z=0)
socket_profile = s3d.poly([(17.5, 0), (47.5, 0), (47.5, 12), (41.5, 20), (23.5, 20), (17.5, 12)])
socket = s3d.at(s3d.extrude("socket", socket_profile, SOCKET_RECESS_DEPTH), z=SOCKET_CLEARANCE)
s3d.join(plate, left_rim, right_rim, front_rim, back_rim, socket)
s3d.chamfer(plate, RIM_TOP_CHAMFER, angle=30)
