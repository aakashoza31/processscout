import sand3d as s3d

BODY_WIDTH = 46.02
BODY_HEIGHT = 53.47
BODY_DEPTH = 101.6
POCKET_LEFT = 43.35
POCKET_RIGHT = 3.24
POCKET_BOTTOM = 3.63
POCKET_TOP = 49.45
POCKET_DEPTH = 45.72

body = s3d.box("Body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
pocket_width = POCKET_LEFT - POCKET_RIGHT
pocket_height = POCKET_TOP - POCKET_BOTTOM
pocket_center_x = BODY_WIDTH / 2 - (POCKET_LEFT + POCKET_RIGHT) / 2
pocket_center_y = (POCKET_BOTTOM + POCKET_TOP) / 2 - BODY_HEIGHT / 2
cutter_depth = POCKET_DEPTH + 1.0
cutter = s3d.at(s3d.box("Pocket cutter", pocket_width, pocket_height, cutter_depth), x=pocket_center_x, y=pocket_center_y, z=BODY_DEPTH - POCKET_DEPTH)
s3d.cut(body, cutter)