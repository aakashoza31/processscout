import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 20.0
HOLE_CHAMFER = 1.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
SLOT_ANGLE = 45.0
MARGIN = 5.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_COUNTERBORE = 3.0
MOUNT_HOLE_COUNTERBORE_DEPTH = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
s3d.chamfer(plate, HOLE_CHAMFER, edges="cut")
slot_offset = PLATE_LENGTH / 2 - MARGIN - SLOT_LENGTH / 2
slot_frames = [s3d.Frame((x, y, PLATE_THICKNESS)).turn(rz=SLOT_ANGLE) for x, y in [(slot_offset, slot_offset), (-slot_offset, slot_offset), (-slot_offset, -slot_offset), (slot_offset, -slot_offset)]]
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=slot_frames)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MARGIN, PLATE_WIDTH - 2 * MARGIN), cbore=(MOUNT_HOLE_COUNTERBORE, MOUNT_HOLE_COUNTERBORE_DEPTH))
rib_count = int((PLATE_LENGTH - 2 * MARGIN) // RIB_SPACING) + 1
rib_pitch = (PLATE_LENGTH - 2 * MARGIN) / (rib_count - 1)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_WIDTH - 2 * MARGIN, RIB_HEIGHT), on=s3d.grid(rib_count, 1, rib_pitch), z=PLATE_THICKNESS)
s3d.join(plate, ribs)