import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
THICKNESS = 6.0
SLOT_LENGTH = 30.0
SLOT_HEIGHT = 14.0
SLOT_OFFSET_X = 0.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = THICKNESS - 2.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 4.0
RIB_MARGIN = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_CSK_DIA = 9.0
MOUNT_SPACING = 30.0
CHAMFER_DIST = 1.0

plate = s3d.extrude("plate", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DIST), THICKNESS)
slot = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_HEIGHT, r=FILLET_RADIUS), THICKNESS)
slot = s3d.at(slot, x=SLOT_OFFSET_X)
s3d.cut(plate, slot)
rib = s3d.box("rib", BASE_LENGTH - 2 * RIB_MARGIN, RIB_THICKNESS, RIB_HEIGHT)
s3d.join(plate, rib)
mount_frame = s3d.Frame((0, BASE_WIDTH / 2, THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING, on=mount_frame), csk=(MOUNT_CSK_DIA, 82))