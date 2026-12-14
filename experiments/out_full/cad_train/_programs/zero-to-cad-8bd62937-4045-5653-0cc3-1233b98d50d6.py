import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 30
ARM_THICKNESS = 12
BEARING_SEAT_DIA = 20
BEARING_SEAT_DEPTH = 6
BEARING_OFFSET_ALONG = 0
TAP_HOLE_DIA = 5
TAP_HOLE_DEPTH = ARM_THICKNESS - 2
TAP_HOLE_SPACING = 20
TAP_HOLE_COUNT = 3
TAP_HOLE_CLEARANCE = 2
RIB_HEIGHT = 4
RIB_WIDTH = 8
RIB_SPACING = 15
SLOT_WIDTH = 5
CHAMFER_SIZE = 1

arm = s3d.extrude("Arm", s3d.rect(ARM_WIDTH, ARM_THICKNESS, chamfer=CHAMFER_SIZE), ARM_LENGTH)
bearing_frame = s3d.Frame((0, ARM_THICKNESS / 2, ARM_LENGTH / 2 + BEARING_OFFSET_ALONG), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(arm, s3d.circle(BEARING_SEAT_DIA), depth=BEARING_SEAT_DEPTH, on=bearing_frame)
tap_frames = [s3d.Frame((ARM_WIDTH / 2, -ARM_THICKNESS / 2 + TAP_HOLE_CLEARANCE, z), normal=(1, 0, 0), up=(0, 0, 1)) for z in [16, 36, 56]]
s3d.hole(arm, TAP_HOLE_DIA, depth=TAP_HOLE_DEPTH, on=tap_frames)
rib_frames = [s3d.Frame((0, ARM_THICKNESS / 2 + RIB_HEIGHT / 2, z)) for z in [15, 30, 45, 60]]
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=rib_frames)
s3d.join(arm, ribs)
slot_depth = ARM_WIDTH / 2 - TAP_HOLE_CLEARANCE
slot_height = ARM_THICKNESS - 2 * TAP_HOLE_CLEARANCE
slot = s3d.box("SlotTool", slot_depth, SLOT_WIDTH, slot_height)
slot = s3d.at(slot, x=-ARM_WIDTH / 2 + slot_depth / 2, z=ARM_LENGTH / 2)
s3d.cut(arm, slot)
arm = s3d.transform(arm, y=-RIB_HEIGHT / 2)