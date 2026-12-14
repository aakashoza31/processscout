import sand3d as s3d

HOUSING_WIDTH = 80.0
HOUSING_DEPTH = 40.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 3.0
POCKET_RADIUS = 12.0
POCKET_DEPTH = 12.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 6.0
NUM_SLOTS = 5
CHAMFER_SIZE = 0.5
TAB_WIDTH = 10.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = WALL_THICKNESS
BOLT_HOLE_DIAMETER = 5.0
BOLT_HOLE_SPACING = 30.0

body = s3d.box("Housing", HOUSING_WIDTH, HOUSING_DEPTH, HOUSING_HEIGHT)
tabs = s3d.at(s3d.box("Tabs", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=HOUSING_WIDTH / 2 + TAB_THICKNESS / 2, z=HOUSING_HEIGHT / 2 - TAB_HEIGHT / 2)
tab_mirror = s3d.transform(s3d.copy(tabs), mirror="x")
s3d.join(body, tabs, tab_mirror)
s3d.pocket(body, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=body.face("top"))
slot_frames = s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING, on=body.face("top"))
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=2.0, on=slot_frames)
hole_frame = s3d.Frame((0, 0, HOUSING_DEPTH / 2 - WALL_THICKNESS / 2), normal=(0, 1, 0))
bolt_frames = s3d.grid(2, 1, BOLT_HOLE_SPACING, on=hole_frame)
s3d.hole(body, BOLT_HOLE_DIAMETER, on=bolt_frames)
s3d.chamfer(body, CHAMFER_SIZE, edges="all")