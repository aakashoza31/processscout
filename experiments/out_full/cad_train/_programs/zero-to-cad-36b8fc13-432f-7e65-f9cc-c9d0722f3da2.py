import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 2.0
POCKET_MARGIN = 10.0
POCKET_DEPTH = 4.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_OFFSET_X = 20.0
SLOT_OFFSET_Y = 0.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 15.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE)
s3d.pocket(plate, s3d.rect(PLATE_LENGTH - 2 * POCKET_MARGIN, PLATE_WIDTH - 2 * POCKET_MARGIN), depth=POCKET_DEPTH, on=plate.face("top"))
slot_y = PLATE_WIDTH / 2 - SLOT_WIDTH / 2 - 5
slot_frames = s3d.grid(2, 2, 2 * SLOT_OFFSET_X, 2 * slot_y)
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames))
s3d.hole(plate, SLOT_WIDTH, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=[(-35, 22), (-5, 22), (5, 22), (35, 22), (-35, -22), (-5, -22), (5, -22), (35, -22)])
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))