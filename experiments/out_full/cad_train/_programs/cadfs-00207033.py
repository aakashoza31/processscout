import sand3d as s3d

OUTER_WIDTH = 43.8
OUTER_LENGTH = 115.8
OUTER_HEIGHT = 24.8
SIDE_WALL = 1.0
DIVIDER_WALL = 1.0
BOTTOM_THICKNESS = 1.0
POCKET_1_END = 19.13
POCKET_2_END = 66.97

body = s3d.box("ParametricTray", OUTER_WIDTH, OUTER_LENGTH, OUTER_HEIGHT)
pocket_width = OUTER_WIDTH - 2 * SIDE_WALL
cutter_height = OUTER_HEIGHT - BOTTOM_THICKNESS + 1.0
pocket_1 = s3d.box("Pocket1", pocket_width, POCKET_1_END - SIDE_WALL, cutter_height)
pocket_1 = s3d.at(pocket_1, y=(SIDE_WALL + POCKET_1_END) / 2 - OUTER_LENGTH / 2, z=BOTTOM_THICKNESS)
pocket_2 = s3d.box("Pocket2", pocket_width, POCKET_2_END - (POCKET_1_END + DIVIDER_WALL), cutter_height)
pocket_2 = s3d.at(pocket_2, y=((POCKET_1_END + DIVIDER_WALL + POCKET_2_END) / 2) - OUTER_LENGTH / 2, z=BOTTOM_THICKNESS)
pocket_3 = s3d.box("Pocket3", pocket_width, (OUTER_LENGTH - SIDE_WALL) - (POCKET_2_END + DIVIDER_WALL), cutter_height)
pocket_3 = s3d.at(pocket_3, y=((POCKET_2_END + DIVIDER_WALL + OUTER_LENGTH - SIDE_WALL) / 2) - OUTER_LENGTH / 2, z=BOTTOM_THICKNESS)
s3d.cut(body, pocket_1, pocket_2, pocket_3)