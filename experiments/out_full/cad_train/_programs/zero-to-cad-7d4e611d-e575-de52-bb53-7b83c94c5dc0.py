import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 6.0
SLOT_MARGIN = 5.0
SLOT_WIDTH = 12.0
HOLE_CLEARANCE_DIA = 4.5
HOLE_SPACING = 15.0
CHAMFER_DIST = 1.5
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 2.0

slot_length = BRACKET_LENGTH - 2 * SLOT_MARGIN
rib_center = SLOT_WIDTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="top")
s3d.pocket(base, s3d.slot(slot_length, SLOT_WIDTH), depth=BRACKET_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, BRACKET_LENGTH, RIB_THICKNESS), on=[s3d.Frame((rib_center, 0, 0)), s3d.Frame((-rib_center, 0, 0))])
s3d.join(base, ribs)