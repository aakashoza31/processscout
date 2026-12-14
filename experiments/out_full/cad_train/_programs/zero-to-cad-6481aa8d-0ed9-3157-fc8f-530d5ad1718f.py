import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 10.0
SOCKET_WIDTH = 40.0
SOCKET_DEPTH = 30.0
SOCKET_MOUTH_FILLET = 2.0
RIB_COUNT = 4
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_OFFSET_Y = -2.0
RIB_RETRACT = 2.0

rib_spacing = SOCKET_WIDTH / (RIB_COUNT + 1)
rib_depth = SOCKET_DEPTH - RIB_RETRACT
rib_center_y = BASE_DEPTH / 2 - SOCKET_DEPTH / 2 + RIB_OFFSET_Y
join_overlap = BASE_THICKNESS * 0.001
rib_total_depth = rib_depth + join_overlap
base_bottom_z = rib_depth - join_overlap / 2

body = s3d.at(s3d.box("XMountSocket", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS), z=base_bottom_z)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, rib_total_depth), on=s3d.grid(RIB_COUNT, 1, rib_spacing), y=rib_center_y)
s3d.join(body, ribs)