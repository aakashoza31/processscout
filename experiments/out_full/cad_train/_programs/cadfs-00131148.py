import sand3d as s3d

PLATE_WIDTH = 75.0
PLATE_LENGTH = 970.0
PLATE_THICKNESS = 0.65
SLOT_RADIUS = 15.0
SLOT_STRAIGHT = 25.0
SLOT_COUNT = 6
SLOT_PITCH = 152.31
SLOT_FIRST_Y = -329.95
SLOT_CENTRE_OFFSET = 50.825

plate = s3d.box("PerforatedPlate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
slot_tool = s3d.extrude("slot cutter", s3d.slot(SLOT_STRAIGHT + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), 3 * PLATE_THICKNESS)
slot_frames = s3d.grid(1, SLOT_COUNT, 0, SLOT_PITCH).move(y=SLOT_CENTRE_OFFSET).turn(rz=90).move(z=-PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames))