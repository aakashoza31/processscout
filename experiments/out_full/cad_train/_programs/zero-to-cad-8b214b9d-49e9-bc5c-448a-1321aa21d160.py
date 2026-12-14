import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 50.0
BRACKET_THICKNESS = 4.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 8.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 4.0
CHAMFER_SIZE = 0.5

bracket = s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS)
slot_tool = s3d.at(s3d.box("Side slot tool", BRACKET_THICKNESS * 3, SLOT_WIDTH, SLOT_LENGTH), x=-BRACKET_WIDTH / 2, z=-(SLOT_LENGTH - BRACKET_THICKNESS) / 2)
s3d.cut(bracket, slot_tool)
rib_tool = s3d.box("Rib tool", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT + BRACKET_THICKNESS)
rib_frames = s3d.grid(6, 1, RIB_WIDTH + RIB_SPACING).move(y=BRACKET_HEIGHT / 2 - RIB_HEIGHT / 2).move(z=BRACKET_THICKNESS - (RIB_HEIGHT + BRACKET_THICKNESS) / 2)
side_frames = s3d.grid(3, 1, RIB_WIDTH + RIB_SPACING).move(y=-(RIB_WIDTH + RIB_SPACING) / 4).move(x=BRACKET_WIDTH / 2 - RIB_WIDTH / 2).move(z=BRACKET_THICKNESS - (RIB_HEIGHT + BRACKET_THICKNESS) / 2)
frames = [*rib_frames, *[f.move(y=-2 * (BRACKET_HEIGHT / 2 - RIB_HEIGHT / 2)) for f in rib_frames], *side_frames, *[f.move(x=-2 * (BRACKET_WIDTH / 2 - RIB_WIDTH / 2)) for f in side_frames]]
s3d.cut(bracket, s3d.at(rib_tool, on=frames))