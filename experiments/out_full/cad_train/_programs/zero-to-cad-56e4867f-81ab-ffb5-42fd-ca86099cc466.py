import sand3d as s3d

OUTER_DIA = 70.0
INNER_DIA = 30.0
FLANGE_THK = 10.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_LEN = 20.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 45.0
BEARING_SEAT_DEPTH = 4.0
BEARING_SEAT_RAD = INNER_DIA / 2.0

flange = s3d.tube("flange", OUTER_DIA, INNER_DIA, FLANGE_THK)
rib = s3d.extrude("rib", s3d.rect(RIB_LEN, RIB_WIDTH), RIB_HEIGHT)
rib = s3d.chamfer(rib, CHAMFER_DIST)
ribs = s3d.at(rib, on=s3d.ring(2, INNER_DIA / 2.0 + RIB_LEN / 2.0), z=FLANGE_THK)
s3d.join(flange, ribs)