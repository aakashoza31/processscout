import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_WIDTH = 20.0
RAIL_HEIGHT = 10.0
WALL_THICKNESS = 1.5
STIFFENER_HEIGHT = 4.0
STIFFENER_MARGIN = 3.0
END_FILLET_RADIUS = 1.2
MOUNT_HOLE_DIA = 3.0
CSK_DIA = 5.0
CSK_ANGLE = 82.0
HOLE_OFFSET_Y = 15.0
HOLE_OFFSET_Z = 0.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 1.0
SLOT_WIDTH = 2.0
SLOT_DEPTH = 3.0

interior_width = RAIL_WIDTH - 2 * WALL_THICKNESS
stiffener_width = interior_width - 2 * STIFFENER_MARGIN
groove_length = RAIL_LENGTH - 2 * HOLE_OFFSET_Y
slot_rect_width = interior_width - 4
cutter_clearance = WALL_THICKNESS

rail = s3d.box("rail", RAIL_WIDTH, RAIL_LENGTH, RAIL_HEIGHT)
s3d.fillet(rail, END_FILLET_RADIUS, edges="all")
stiffener = s3d.at(s3d.box("stiffener", stiffener_width, RAIL_LENGTH, STIFFENER_HEIGHT), z=(RAIL_HEIGHT - STIFFENER_HEIGHT) / 2)
rail = s3d.join(rail, stiffener)
side_frames = [s3d.Frame((RAIL_WIDTH / 2, -HOLE_OFFSET_Y / 2, RAIL_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((RAIL_WIDTH / 2, HOLE_OFFSET_Y / 2, RAIL_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-RAIL_WIDTH / 2, -HOLE_OFFSET_Y / 2, RAIL_HEIGHT / 2), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-RAIL_WIDTH / 2, HOLE_OFFSET_Y / 2, RAIL_HEIGHT / 2), normal=(-1, 0, 0), up=(0, 0, 1))]
s3d.hole(rail, MOUNT_HOLE_DIA, depth=RAIL_WIDTH + 2 * cutter_clearance, csk=(CSK_DIA, CSK_ANGLE), on=side_frames)
rail = s3d.cut(rail, s3d.at(s3d.box("top_groove", GROOVE_WIDTH, groove_length, GROOVE_DEPTH + cutter_clearance), z=RAIL_HEIGHT - GROOVE_DEPTH / 2 + cutter_clearance / 2 - (GROOVE_DEPTH + cutter_clearance) / 2))
rail = s3d.cut(rail, s3d.at(s3d.box("bottom_slot", slot_rect_width, groove_length, SLOT_DEPTH + cutter_clearance), z=SLOT_DEPTH / 2 - cutter_clearance / 2 - (SLOT_DEPTH + cutter_clearance) / 2))