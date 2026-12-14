import sand3d as s3d

COVER_DIAMETER = 80.0
COVER_THICKNESS = 8.0
HUB_DIAMETER = 30.0
SHAFT_DIAMETER = 12.0
SLOT_WIDTH = 10.0
SLOT_OFFSET = HUB_DIAMETER / 2 - SLOT_WIDTH / 2
CHAMFER_DISTANCE = 0.8
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0

cover = s3d.cylinder("Cover", COVER_DIAMETER, COVER_THICKNESS)
s3d.hole(cover, SHAFT_DIAMETER)
slot = s3d.cylinder("Slot cylinder", SLOT_WIDTH, COVER_THICKNESS * 2)
slot = s3d.at(slot, y=SLOT_OFFSET, z=-COVER_THICKNESS / 2)
extension = s3d.extrude("Slot extension", s3d.rect(SLOT_WIDTH, SLOT_WIDTH), COVER_THICKNESS * 2)
extension = s3d.at(extension, y=SLOT_OFFSET + SLOT_WIDTH / 2, z=-COVER_THICKNESS / 2)
s3d.join(slot, extension)
s3d.cut(cover, slot)
s3d.hole(cover, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))
s3d.chamfer(cover, CHAMFER_DISTANCE, edges="bottom")