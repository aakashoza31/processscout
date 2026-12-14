import sand3d as s3d

PLATE_SIZE = 80
THICKNESS = 5
RIB_WIDTH = 6
RIB_THICKNESS = 2
RIB_SPACING = 12
NUM_RIBS = 5
CENTRAL_HOLE_DIA = 12
SLOT_LENGTH = PLATE_SIZE * 0.6
SLOT_WIDTH = 10
SLOT_OFFSET = PLATE_SIZE * 0.25
CHAMFER_SIZE = 0.4
CORNER_RADIUS = 2
RIB_LENGTH = PLATE_SIZE * 0.8
CUTTER_DEPTH = THICKNESS + RIB_THICKNESS + 2

plate = s3d.extrude("Plate", s3d.rect(PLATE_SIZE, PLATE_SIZE, r=CORNER_RADIUS), THICKNESS)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_THICKNESS), on=s3d.grid(NUM_RIBS, 1, RIB_SPACING), z=THICKNESS)
s3d.join(plate, ribs)
s3d.hole(plate, CENTRAL_HOLE_DIA)
slot_frames = [s3d.Frame().move(y=SLOT_OFFSET), s3d.Frame().move(y=-SLOT_OFFSET)]
slot_cutters = s3d.at(s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), CUTTER_DEPTH), on=slot_frames)
s3d.cut(plate, slot_cutters)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")