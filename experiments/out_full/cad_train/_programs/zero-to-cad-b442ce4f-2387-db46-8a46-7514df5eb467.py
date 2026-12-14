import sand3d as s3d

OUTER_RADIUS = 45
INNER_RADIUS = 30
THICKNESS = 8
TAB_WIDTH = 6
TAB_DEPTH = 12
TAB_HEIGHT = 10
SLOT_WIDTH = 3
SLOT_POCKET_DEPTH = 2
NUM_SLOTS = 5
CLEARANCE = 2

frame = s3d.extrude("frame", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(frame, 2 * INNER_RADIUS)
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT), on=[s3d.Frame((OUTER_RADIUS - TAB_WIDTH / 2, 0, 0)), s3d.Frame((0, OUTER_RADIUS - TAB_WIDTH / 2, 0)), s3d.Frame((-(OUTER_RADIUS - TAB_WIDTH / 2), 0, 0)), s3d.Frame((0, -(OUTER_RADIUS - TAB_WIDTH / 2), 0))])
s3d.join(frame, tabs)
# Only the +X tab has a top-face pocket; its floor is two mm below the tab top.
pocket_tool = s3d.at(s3d.box("pocket tool", SLOT_WIDTH, SLOT_WIDTH, SLOT_POCKET_DEPTH + CLEARANCE), x=OUTER_RADIUS - SLOT_POCKET_DEPTH - 2, z=TAB_HEIGHT - (SLOT_POCKET_DEPTH + CLEARANCE) / 2)
s3d.cut(frame, pocket_tool)
# Retain the portion above the original split plane by intersecting with a box.
split_height = TAB_HEIGHT - THICKNESS / 2
split_tool = s3d.at(s3d.box("split tool", 2 * (OUTER_RADIUS + CLEARANCE), 2 * (OUTER_RADIUS + CLEARANCE), THICKNESS + TAB_HEIGHT + CLEARANCE), z=split_height)
s3d.intersect(frame, split_tool)
