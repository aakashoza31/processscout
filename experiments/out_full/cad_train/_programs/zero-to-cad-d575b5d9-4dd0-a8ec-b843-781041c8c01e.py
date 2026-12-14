import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 6.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
SLOT_SPACING = 12.0
EDGE_MARGIN = 8.0
CHAMFER_DISTANCE = 2.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 12.0
SCREW_DIAMETER = 4.5
TAB_WIDTH = 12.0
TAB_LENGTH = 20.0
TAB_THICKNESS = 6.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 4.0

plate = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
left_tab = s3d.at(s3d.box("Left tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), x=-BRACKET_LENGTH / 2 + TAB_WIDTH / 2)
right_tab = s3d.at(s3d.box("Right tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), x=BRACKET_LENGTH / 2 - TAB_WIDTH / 2)
front_rib = s3d.at(s3d.box("Front rib", RIB_HEIGHT, RIB_THICKNESS, BRACKET_THICKNESS), y=BRACKET_WIDTH / 2 - RIB_THICKNESS / 2)
back_rib = s3d.at(s3d.box("Back rib", RIB_HEIGHT, RIB_THICKNESS, BRACKET_THICKNESS), y=-BRACKET_WIDTH / 2 + RIB_THICKNESS / 2)
s3d.join(plate, boss, left_tab, right_tab, front_rib, back_rib)

slot_profile = s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=CHAMFER_DISTANCE)
slot_center = -BRACKET_LENGTH / 2 + EDGE_MARGIN + SLOT_LENGTH / 2 + SLOT_SPACING * 5 / 2
slot_frames = s3d.grid(6, 1, SLOT_SPACING).move(x=slot_center, z=BRACKET_THICKNESS)
s3d.pocket(plate, slot_profile, depth=BRACKET_THICKNESS, on=slot_frames)
s3d.hole(plate, SCREW_DIAMETER, depth=BOSS_HEIGHT)