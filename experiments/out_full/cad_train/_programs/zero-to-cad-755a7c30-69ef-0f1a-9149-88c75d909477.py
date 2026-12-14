import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 8.0
RIB_WIDTH = 3.0
RIB_DEPTH = 2.0
RIB_HEIGHT = 2.0
RIB_SPACING = 6.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 12.0
SLOT_SPACING_X = 10.0
SLOT_SPACING_Y = 12.0
CHAMFER_SIZE = 1.0

base = s3d.extrude("Base", s3d.rect(COVER_LENGTH, COVER_WIDTH, chamfer=CHAMFER_SIZE), COVER_THICKNESS)
num_ribs_x = int((COVER_LENGTH - 2 * RIB_SPACING) // (RIB_WIDTH + RIB_SPACING))
num_ribs_y = int((COVER_WIDTH - 2 * RIB_SPACING) // (RIB_WIDTH + RIB_SPACING))
rib_pitch_x = RIB_WIDTH + RIB_SPACING
rib_pitch_y = RIB_WIDTH + RIB_SPACING
rib_top = s3d.at(s3d.box("Top rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=COVER_THICKNESS, on=s3d.grid(num_ribs_x, 1, rib_pitch_x).move(y=COVER_WIDTH / 2 - RIB_DEPTH / 2))
rib_bottom = s3d.at(s3d.box("Bottom rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=COVER_THICKNESS, on=s3d.grid(num_ribs_x, 1, rib_pitch_x).move(y=-COVER_WIDTH / 2 + RIB_DEPTH / 2))
rib_right = s3d.at(s3d.box("Right rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), z=COVER_THICKNESS, on=s3d.grid(1, num_ribs_y, 0, rib_pitch_y).move(x=COVER_LENGTH / 2 - RIB_DEPTH / 2))
rib_left = s3d.at(s3d.box("Left rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), z=COVER_THICKNESS, on=s3d.grid(1, num_ribs_y, 0, rib_pitch_y).move(x=-COVER_LENGTH / 2 + RIB_DEPTH / 2))
s3d.join(base, rib_top, rib_bottom, rib_right, rib_left)

slots_x = int((COVER_LENGTH - 2 * SLOT_SPACING_X) // (SLOT_WIDTH + SLOT_SPACING_X))
slots_y = int((COVER_WIDTH - 2 * SLOT_SPACING_Y) // (SLOT_HEIGHT + SLOT_SPACING_Y))
slot_pitch_x = SLOT_WIDTH + SLOT_SPACING_X
slot_pitch_y = SLOT_HEIGHT + SLOT_SPACING_Y
slot_cut_depth = COVER_THICKNESS + 0.1
slot_tool = s3d.at(s3d.box("Vent cutter", SLOT_WIDTH, SLOT_HEIGHT, slot_cut_depth), z=-0.1)
vent_frames = s3d.grid(slots_x, slots_y, slot_pitch_x, slot_pitch_y)
s3d.cut(base, s3d.at(slot_tool, on=vent_frames))