import sand3d as s3d

BLOCK_LEN = 80.0
BLOCK_WID = 60.0
BLOCK_HGT = 15.0
HUB_R = 12.0
HUB_H = 10.0
BLIND_HOLE_D = 4.0
BLIND_HOLE_DPTH = 8.0
BLIND_HOLE_ROWS = 2
BLIND_HOLE_COLS = 3
BLIND_SPACING_X = 20.0
BLIND_SPACING_Y = 15.0
EDGE_F = 2.0
EDGE_C = 0.8
MOUNT_HOLE_D = 6.0
MOUNT_OFFSET = 10.0
RIB_THK = 4.0
RIB_HGT = 6.0

plate = s3d.extrude("Plate", s3d.rect(BLOCK_LEN, BLOCK_WID, r=EDGE_F), BLOCK_HGT)
hub = s3d.chamfer(s3d.at(s3d.cylinder("Hub", 2 * HUB_R, HUB_H), z=BLOCK_HGT), EDGE_C, edges="top", angle=30)
s3d.join(plate, hub)
s3d.hole(plate, MOUNT_HOLE_D, on=s3d.grid(1, 2, 0, BLOCK_WID - 2 * MOUNT_OFFSET).move(y=0).offset(0))