import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
FRAME_WIDTH = 10.0
FRAME_HEIGHT = 8.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 25.0
GRID_COLUMNS = 4
GRID_ROWS = 2
CHAMFER_SIZE = 0.5
RIB_HEIGHT = 4.0
RIB_WIDTH = 10.0
RIB_LENGTH = 60.0
POCKET_WIDTH = 40.0
POCKET_LENGTH = 40.0
POCKET_DEPTH = 4.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0

base = s3d.at(s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=RIB_HEIGHT)
frame = s3d.at(s3d.extrude("upper_frame", s3d.rect(BASE_LENGTH, BASE_WIDTH), FRAME_HEIGHT), z=RIB_HEIGHT + BASE_THICKNESS)
opening = s3d.at(s3d.extrude("frame_opening", s3d.rect(BASE_LENGTH - 2 * FRAME_WIDTH, BASE_WIDTH - 2 * FRAME_WIDTH), FRAME_HEIGHT + CHAMFER_SIZE), z=RIB_HEIGHT + BASE_THICKNESS)
frame = s3d.cut(frame, opening)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(GRID_COLUMNS, GRID_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
slot = s3d.at(s3d.extrude("slot_cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + FRAME_HEIGHT + RIB_HEIGHT), z=0)
s3d.cut(base, slot)
rib = s3d.at(s3d.box("underside_rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=-BASE_LENGTH / 2 + RIB_WIDTH / 2, z=0)
s3d.join(base, rib)