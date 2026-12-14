import sand3d as s3d

OVERALL_WIDTH = 80
OVERALL_HEIGHT = 40
THICKNESS = 5
TAB_WIDTH = 15
TAB_HEIGHT = 12
BODY_WIDTH = OVERALL_WIDTH - 2 * TAB_WIDTH
BEARING_GAP = 20
BEARING_DEPTH = 8
CLEARANCE_SLOT_WIDTH = 6
CLEARANCE_SLOT_LENGTH = 30
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 3
EDGE_CHAMFER = 0.8

body = s3d.extrude("body", s3d.rect(BODY_WIDTH, OVERALL_HEIGHT), THICKNESS)
left_tab = s3d.at(s3d.box("left tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), x=-(BODY_WIDTH / 2 + TAB_WIDTH / 2), y=-(OVERALL_HEIGHT / 2 - TAB_HEIGHT / 2))
right_tab = s3d.at(s3d.box("right tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), x=BODY_WIDTH / 2 + TAB_WIDTH / 2, y=-(OVERALL_HEIGHT / 2 - TAB_HEIGHT / 2))
s3d.join(body, left_tab, right_tab)
pocket_height = OVERALL_HEIGHT - 2 * TAB_HEIGHT
pocket_tool = s3d.at(s3d.box("bearing pocket tool", BEARING_GAP, pocket_height, BEARING_DEPTH + THICKNESS), z=THICKNESS - BEARING_DEPTH / 2 - (BEARING_DEPTH + THICKNESS) / 2)
s3d.cut(body, pocket_tool)
slot_tool = s3d.box("clearance slot tool", CLEARANCE_SLOT_WIDTH, CLEARANCE_SLOT_LENGTH, 2 * THICKNESS)
s3d.cut(body, slot_tool)
s3d.chamfer(body, EDGE_CHAMFER, edges="side")