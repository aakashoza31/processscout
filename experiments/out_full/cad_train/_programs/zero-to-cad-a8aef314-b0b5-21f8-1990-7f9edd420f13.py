import sand3d as s3d

BODY_WIDTH = 80.0
BODY_HEIGHT = 30.0
SHEET_THICKNESS = 5.0
TAB_LEN = 25.0
TAB_HEIGHT = 12.0
SLOT_LEN = 70.0
SLOT_WID = 10.0
HOLE_DIA = 3.0
HOLE_PITCH = 8.0
EDGE_CHAMFER = 0.8
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0

plate = s3d.extrude("Plate", s3d.poly([(-BODY_WIDTH / 2 - TAB_LEN / 2, -BODY_HEIGHT / 2), (BODY_WIDTH / 2 - TAB_LEN / 2, -BODY_HEIGHT / 2), (BODY_WIDTH / 2 - TAB_LEN / 2, -TAB_HEIGHT / 2), (BODY_WIDTH / 2 + TAB_LEN / 2, -TAB_HEIGHT / 2), (BODY_WIDTH / 2 + TAB_LEN / 2, TAB_HEIGHT / 2), (BODY_WIDTH / 2 - TAB_LEN / 2, TAB_HEIGHT / 2), (BODY_WIDTH / 2 - TAB_LEN / 2, BODY_HEIGHT / 2), (-BODY_WIDTH / 2 - TAB_LEN / 2, BODY_HEIGHT / 2)]), SHEET_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, angle=30)
s3d.pocket(plate, s3d.slot(SLOT_LEN, SLOT_WID), depth=SHEET_THICKNESS, on=plate.face("top").move(x=-TAB_LEN / 2))
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=SHEET_THICKNESS / 2, on=s3d.grid(7, 1, RIB_SPACING, on=plate.face("bottom")).move(x=-TAB_LEN / 2 + RIB_SPACING / 2 - (RIB_SPACING - BODY_WIDTH % RIB_SPACING) / 2))