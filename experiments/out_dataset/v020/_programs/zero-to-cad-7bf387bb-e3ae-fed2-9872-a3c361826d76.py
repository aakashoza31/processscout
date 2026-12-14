import sand3d as s3d
import math

BASE_FLAT = 60
BASE_THICK = 10
RIB_W = 15
RIB_H = 30
RIB_T = 8
CLEARANCE_HOLE_D = 12
MOUNT_HOLE_D = 8
MOUNT_OFFSET = 20
SIDE_RIB_W = 6
SIDE_RIB_H = 20
SIDE_RIB_T = 4
CHAMFER = 1

base = s3d.extrude("base", s3d.polygon(6, BASE_FLAT / math.cos(math.pi / 6)), BASE_THICK)
central_rib = s3d.at(s3d.box("central rib", RIB_W, RIB_T, RIB_H), z=BASE_THICK)
ribs = s3d.at(s3d.box("side rib", SIDE_RIB_W, SIDE_RIB_T, SIDE_RIB_H), on=s3d.ring(6, BASE_FLAT / 2 + SIDE_RIB_T / 2), z=BASE_THICK)
s3d.join(base, central_rib, ribs)
s3d.hole(base, CLEARANCE_HOLE_D)
s3d.hole(base, MOUNT_HOLE_D, on=[(MOUNT_OFFSET, 0), (-MOUNT_OFFSET, 0), (0, MOUNT_OFFSET), (0, -MOUNT_OFFSET)])
s3d.chamfer(base, CHAMFER, edges="side")