import sand3d as s3d

HALF_WIDTH = 42.5
HALF_LENGTH = 60.0
WALL_HEIGHT = 8.75
WALL_THICKNESS = 2.0
FLOOR_THICKNESS = WALL_HEIGHT - 6.75
SLOT_RADIUS = 10.0
SLOT_END_Y = -10.0
TAB_WIDTH = 1.0
TAB_LENGTH = 10.0
TAB_HEIGHT = 6.75

tray = s3d.extrude("Tray", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH), FLOOR_THICKNESS)
left_rail = s3d.at(s3d.extrude("Left rail", s3d.rect(WALL_THICKNESS, 2 * HALF_LENGTH), WALL_HEIGHT), x=-HALF_WIDTH + WALL_THICKNESS / 2)
right_rail = s3d.at(s3d.extrude("Right rail", s3d.rect(WALL_THICKNESS, 2 * HALF_LENGTH), WALL_HEIGHT), x=HALF_WIDTH - WALL_THICKNESS / 2)
back_rail = s3d.at(s3d.extrude("Back rail", s3d.rect(2 * HALF_WIDTH, WALL_THICKNESS), WALL_HEIGHT), y=HALF_LENGTH - WALL_THICKNESS / 2)
front_rail = s3d.at(s3d.extrude("Front rail", s3d.rect(2 * HALF_WIDTH, WALL_THICKNESS), WALL_HEIGHT), y=-HALF_LENGTH + WALL_THICKNESS / 2)
s3d.join(tray, left_rail, right_rail, back_rail, front_rail)
slot_profile = s3d.poly([(-SLOT_RADIUS, -HALF_LENGTH - 1), (SLOT_RADIUS, -HALF_LENGTH - 1), (SLOT_RADIUS, SLOT_END_Y), s3d.arc(center=(0, SLOT_END_Y), r=SLOT_RADIUS, start=0, end=180), (-SLOT_RADIUS, -HALF_LENGTH - 1)])
slot = s3d.extrude("Slot tool", slot_profile, WALL_HEIGHT + 2)
s3d.at(slot, z=-1)
s3d.cut(tray, slot)
tab = s3d.box("Rail tab", WALL_THICKNESS, TAB_WIDTH, TAB_HEIGHT)
tabs_left = s3d.at(tab, on=s3d.grid(1, 2, 0, 80).move(x=-HALF_WIDTH + WALL_THICKNESS / 2), z=WALL_HEIGHT)
tabs_right = [s3d.transform(s3d.copy(piece), mirror="x") for piece in tabs_left]
s3d.join(tray, tabs_left, tabs_right)