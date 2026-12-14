import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 70.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 12.0
NUM_SLOTS = 4
CENTRAL_HOLE_DIAMETER = 12.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_LENGTH = PLATE_LENGTH - 20.0

base = s3d.extrude("Base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS, on=s3d.Frame((0, 0, RIB_HEIGHT)))
ribs = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 2, 0, SLOT_SPACING))
s3d.join(base, ribs)
cut_depth = PLATE_THICKNESS + RIB_HEIGHT + CHAMFER_SIZE
slot_tool = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), cut_depth)
slot_frames = s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING)
s3d.cut(base, s3d.at(slot_tool, on=slot_frames))
s3d.hole(base, CENTRAL_HOLE_DIAMETER, on=(0, 0))