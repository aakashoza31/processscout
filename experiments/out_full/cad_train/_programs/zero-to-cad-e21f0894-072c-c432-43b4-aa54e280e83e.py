import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 10.0
BASE_CHAMFER = 1.5
SLOT_WIDTH = 30.0
SLOT_DEPTH = 20.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0

base = s3d.at(s3d.extrude("XMountSocket", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=BASE_CHAMFER), BASE_THICKNESS), z=-BASE_THICKNESS)
slot = s3d.at(s3d.box("through slot tool", SLOT_WIDTH, SLOT_DEPTH, BASE_THICKNESS * 1.5), z=-BASE_THICKNESS)
s3d.cut(base, slot)
rib = s3d.at(s3d.box("SlotRib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=-BASE_THICKNESS)
s3d.join(base, rib)