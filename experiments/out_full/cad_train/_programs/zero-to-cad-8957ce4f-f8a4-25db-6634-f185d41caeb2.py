import sand3d as s3d

PLATE_WIDTH = 100
PLATE_DEPTH = 80
PLATE_THICKNESS = 6
RIB_THICKNESS = 2
RIB_HEIGHT = 4
HOLE_DIAMETER = 6
SLOT_LENGTH = 12
SLOT_WIDTH = 6
PITCH_X = 20
PITCH_Y = 20
NUM_X = 4
NUM_Y = 3
CHAMFER_SIZE = 0.5
OVERLAP = 0.5

plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS), z=0)
rib = s3d.extrude("Perimeter rib", s3d.rect(PLATE_WIDTH + 2 * RIB_THICKNESS, PLATE_DEPTH + 2 * RIB_THICKNESS), RIB_HEIGHT, on=s3d.Frame((0, 0, PLATE_THICKNESS / 2 + PLATE_THICKNESS / 2 - OVERLAP)))
opening = s3d.extrude("Rib opening", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), RIB_HEIGHT + 2 * OVERLAP, on=s3d.Frame((0, 0, PLATE_THICKNESS / 2 + PLATE_THICKNESS / 2 - 2 * OVERLAP)))
s3d.cut(rib, opening)
s3d.chamfer(rib, CHAMFER_SIZE, edges="top")
s3d.join(plate, rib)
slots = s3d.extrude("Slot cutters", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT + 2 * OVERLAP, on=s3d.Frame((0, 0, 0)))
s3d.cut(plate, s3d.at(slots, on=s3d.grid(NUM_X, NUM_Y, PITCH_X, PITCH_Y)))