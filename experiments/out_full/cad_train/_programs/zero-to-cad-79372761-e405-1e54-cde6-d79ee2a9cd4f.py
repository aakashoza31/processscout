import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 30
PLATE_THICKNESS = 8
RIB_HEIGHT = 4
RIB_WIDTH = 6
RIB_SPACING = 20
EDGE_CLEARANCE = 4
SLOT_WIDTH = 8
SLOT_EDGE_RADIUS = 2
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_OFFSET = 6
CHAMFER_SIZE = 0.5

MID_LENGTH = PLATE_LENGTH - PLATE_WIDTH
RIB_LENGTH = PLATE_WIDTH - 2 * EDGE_CLEARANCE
SLOT_BODY_LENGTH = PLATE_LENGTH - 2 * SLOT_EDGE_RADIUS
SLOT_RECT_LENGTH = SLOT_BODY_LENGTH - 2 * SLOT_EDGE_RADIUS
CUTTER_DEPTH = PLATE_THICKNESS + RIB_HEIGHT + 2
HOLE_X = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
HOLE_Y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET

base = s3d.extrude("Parametric slotted plate", s3d.rect(MID_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
ends = s3d.at(s3d.cylinder("plate end", PLATE_WIDTH, PLATE_THICKNESS), on=s3d.ring(2, MID_LENGTH / 2, angle=180))
s3d.join(base, ends)
ribs = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
ribs = s3d.at(ribs, on=s3d.grid(2, 1, RIB_SPACING))
s3d.join(base, ribs)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_RECT_LENGTH, SLOT_WIDTH), CUTTER_DEPTH)
slot_ends = s3d.at(s3d.cylinder("slot end", 2 * SLOT_EDGE_RADIUS, CUTTER_DEPTH), on=s3d.grid(2, 1, SLOT_RECT_LENGTH))
s3d.join(slot, slot_ends)
s3d.cut(base, slot)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))