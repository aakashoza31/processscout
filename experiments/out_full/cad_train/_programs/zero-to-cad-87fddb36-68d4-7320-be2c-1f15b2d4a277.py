import sand3d as s3d

OUTER_RADIUS = 45.0
DISK_THICKNESS = 8.0
CENTRAL_HOLE_RADIUS = 10.0
CENTRAL_BOSS_RADIUS = 20.0
CENTRAL_BOSS_HEIGHT = 4.0
XMOUNT_SOCKET_WIDTH = 30.0
XMOUNT_SOCKET_DEPTH = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_COUNT = 12
CHAMFER_LEN = 1.0

base = s3d.cylinder("disk", 2 * OUTER_RADIUS, DISK_THICKNESS)
s3d.hole(base, 2 * CENTRAL_HOLE_RADIUS)
s3d.cut(base, s3d.box("socket cutter", XMOUNT_SOCKET_WIDTH, XMOUNT_SOCKET_DEPTH, DISK_THICKNESS))
boss = s3d.cylinder("boss", 2 * CENTRAL_BOSS_RADIUS, CENTRAL_BOSS_HEIGHT)
s3d.join(base, boss)
rib_center_radius = OUTER_RADIUS - RIB_WIDTH / 2
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, DISK_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(base, ribs)
