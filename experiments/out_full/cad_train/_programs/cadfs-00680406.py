import sand3d as s3d

PLATE_WIDTH = 25
PLATE_LENGTH = 30
PLATE_THICKNESS = 4
EXTRUDE_OFFSET = 25
SLOT_WIDTH = 5
SLOT_LENGTH = 20
SLOT_X_POSITION_1 = 5
SLOT_X_POSITION_2 = 15
SLOT_Y_OFFSET = 5
EDGE_CHAMFER = 1.2

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), PLATE_THICKNESS)
plate = s3d.chamfer(plate, EDGE_CHAMFER, angle=45)
slots = s3d.at(
    s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + 2),
    on=[
        s3d.Frame((-PLATE_WIDTH / 2 + SLOT_X_POSITION_1 + SLOT_WIDTH / 2, -PLATE_LENGTH / 2 + SLOT_Y_OFFSET + SLOT_LENGTH / 2, -1)),
        s3d.Frame((-PLATE_WIDTH / 2 + SLOT_X_POSITION_2 + SLOT_WIDTH / 2, -PLATE_LENGTH / 2 + SLOT_Y_OFFSET + SLOT_LENGTH / 2, -1)),
    ],
)
plate = s3d.cut(plate, slots)