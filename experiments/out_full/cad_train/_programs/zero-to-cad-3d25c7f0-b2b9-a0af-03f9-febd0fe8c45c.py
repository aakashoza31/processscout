import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 30.0
EXTRUDE_LENGTH = 100.0
SLOT_WIDTH = 30.0
SLOT_DEPTH = 12.0
FILLET_RADIUS = 2.0
COUNTERBORE_DIA = 8.0
COUNTERSINK_DEPTH = 3.0
THROUGH_HOLE_DIA = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_MARGIN = 6.0

part = s3d.box("Part", OUTER_WIDTH, EXTRUDE_LENGTH, OUTER_HEIGHT)
slot_bottom_y = OUTER_HEIGHT / 2 - SLOT_DEPTH
slot_profile = s3d.poly([
    (-SLOT_WIDTH / 2, OUTER_HEIGHT / 2),
    (-SLOT_WIDTH / 2, slot_bottom_y),
    s3d.arc(center=(-SLOT_WIDTH / 2 + FILLET_RADIUS, slot_bottom_y), r=FILLET_RADIUS, start=180, end=270),
    (SLOT_WIDTH / 2 - 2 * FILLET_RADIUS, slot_bottom_y - FILLET_RADIUS),
    s3d.arc(center=(SLOT_WIDTH / 2 - FILLET_RADIUS, slot_bottom_y), r=FILLET_RADIUS, start=270, end=360),
    (SLOT_WIDTH / 2, OUTER_HEIGHT / 2),
])
slot_tool = s3d.extrude("Slot", slot_profile, OUTER_HEIGHT + 2 * OUTER_HEIGHT)
slot_tool = s3d.at(slot_tool, y=0, z=-OUTER_HEIGHT)
s3d.cut(part, slot_tool)
s3d.hole(part, THROUGH_HOLE_DIA, on=(0, slot_bottom_y))
s3d.hole(part, COUNTERBORE_DIA, depth=COUNTERSINK_DEPTH, cbore=(COUNTERBORE_DIA, COUNTERSINK_DEPTH), on=(0, slot_bottom_y))
mount_y = -EXTRUDE_LENGTH / 4
mount_z = MOUNT_MARGIN
mount_frame = s3d.Frame((0, mount_y, mount_z), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(part, MOUNT_HOLE_DIA, on=mount_frame)
