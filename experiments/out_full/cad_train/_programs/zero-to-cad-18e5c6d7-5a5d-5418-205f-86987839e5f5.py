import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 100.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
HOLE_RADIUS = 3.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
HOLE_ROWS = 3
HOLE_COLS = 4
SLOT_LENGTH = 70.0
SLOT_WIDTH = 6.0
CHAMFER_SIZE = 0.8
CORNER_RADIUS = 2.0

RIB_COUNT_X = int((PLATE_WIDTH - RIB_WIDTH) // RIB_SPACING) + 1
RIB_COUNT_Y = int((PLATE_LENGTH - RIB_WIDTH) // RIB_SPACING) + 1
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, r=CORNER_RADIUS), PLATE_THICKNESS)
ribs_top = s3d.at(s3d.box("side ribs", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(RIB_COUNT_X, 1, RIB_SPACING), y=PLATE_LENGTH / 2 + RIB_HEIGHT / 2)
ribs_bottom = s3d.at(s3d.box("side ribs opposite", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(RIB_COUNT_X, 1, RIB_SPACING), y=-(PLATE_LENGTH / 2 + RIB_HEIGHT / 2))
ribs_right = s3d.at(s3d.box("end ribs", RIB_HEIGHT, RIB_WIDTH, PLATE_THICKNESS), on=s3d.grid(1, RIB_COUNT_Y, 0, RIB_SPACING), x=PLATE_WIDTH / 2 + RIB_HEIGHT / 2)
ribs_left = s3d.at(s3d.box("end ribs opposite", RIB_HEIGHT, RIB_WIDTH, PLATE_THICKNESS), on=s3d.grid(1, RIB_COUNT_Y, 0, RIB_SPACING), x=-(PLATE_WIDTH / 2 + RIB_HEIGHT / 2))
s3d.join(plate, ribs_top, ribs_bottom, ribs_right, ribs_left)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * RIB_HEIGHT + 2)
slot = s3d.at(slot, rz=90, z=-RIB_HEIGHT - 1)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=30)
