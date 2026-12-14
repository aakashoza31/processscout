import sand3d as s3d

SOCKET_OUTER_DIAMETER = 70.0
SOCKET_LENGTH = 80.0
WALL_THICKNESS = 5.0
CHAMFER_SIZE = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
RIB_CENTER_RATIO = 0.6
THREAD_DEPTH = 2.5
THREAD_CLEARANCE = 0.5
THREAD_START_RATIO = 0.1
THREAD_LENGTH_RATIO = 0.8

inner_radius = SOCKET_OUTER_DIAMETER / 2 - WALL_THICKNESS
outer_radius = SOCKET_OUTER_DIAMETER / 2
rib_center_z = SOCKET_LENGTH * RIB_CENTER_RATIO
thread_start_z = SOCKET_LENGTH * THREAD_START_RATIO
thread_len = SOCKET_LENGTH * THREAD_LENGTH_RATIO
top_radius = inner_radius - THREAD_CLEARANCE
bottom_radius = top_radius - THREAD_DEPTH

socket = s3d.revolve("XMountSocket", [
    (inner_radius, 0.0),
    (inner_radius, SOCKET_LENGTH - CHAMFER_SIZE),
    (inner_radius + CHAMFER_SIZE, SOCKET_LENGTH),
    (outer_radius - CHAMFER_SIZE, SOCKET_LENGTH),
    (outer_radius, SOCKET_LENGTH - CHAMFER_SIZE),
    (outer_radius, rib_center_z + RIB_HEIGHT / 2),
    (outer_radius + RIB_THICKNESS, rib_center_z + RIB_HEIGHT / 2),
    (outer_radius + RIB_THICKNESS, rib_center_z - RIB_HEIGHT / 2),
    (outer_radius, rib_center_z - RIB_HEIGHT / 2),
    (outer_radius, 0.0),
])