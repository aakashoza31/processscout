import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 5.0
BASE_CORNER_RADIUS = 2.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 22.0
INNER_FILLET = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 20.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_COUNT = 2
CHAMFER_DISTANCE = 0.8

slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=INNER_FILLET), BASE_HEIGHT)
base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_HEIGHT)
s3d.cut(base, s3d.at(slot, z=-BASE_HEIGHT * 0.1))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, BASE_WIDTH), RIB_HEIGHT), on=s3d.grid(1, RIB_COUNT, 0, BASE_DEPTH / (RIB_COUNT + 1)))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side", angle=89)
