import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 12.0
CENTRAL_RECESS_DIA = 30.0
CENTRAL_RECESS_DEPTH = 8.0
EXTERNAL_CHAMFER = 2.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_OFFSET_X = LENGTH / 2 - EXTERNAL_CHAMFER - SLOT_LENGTH / 2
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_CUT_DEPTH = 2.0
RIB_COUNT = 3
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0
RIB_SPACING = LENGTH / (RIB_COUNT + 1)
CUTTER_EXTRA = 1.0

plate = s3d.extrude("Plate", s3d.rect(LENGTH, WIDTH, chamfer=EXTERNAL_CHAMFER), THICKNESS)
s3d.pocket(plate, s3d.circle(CENTRAL_RECESS_DIA), depth=CENTRAL_RECESS_DEPTH, on=plate.face("top"))
side_slot = s3d.extrude("SideSlot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + CUTTER_EXTRA, both=True)
positive_slot = s3d.at(s3d.copy(side_slot), x=SLOT_OFFSET_X, y=WIDTH / 2 - THICKNESS / 2 + CUTTER_EXTRA / 2, z=THICKNESS / 2, rx=90)
negative_slot = s3d.at(side_slot, x=-SLOT_OFFSET_X, y=-WIDTH / 2 + THICKNESS / 2 - CUTTER_EXTRA / 2, z=THICKNESS / 2, rx=-90)
s3d.cut(plate, positive_slot, negative_slot)

rib_tool = s3d.extrude("RibPocket", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_CUT_DEPTH + CUTTER_EXTRA)
rib_frames = s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(z=THICKNESS - RIB_CUT_DEPTH)
s3d.cut(plate, s3d.at(rib_tool, on=rib_frames))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))