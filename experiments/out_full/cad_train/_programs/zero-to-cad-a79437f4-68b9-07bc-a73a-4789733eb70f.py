import sand3d as s3d

BASE_LENGTH = 80
BASE_WIDTH = 50
BASE_THICKNESS = 8
EDGE_MARGIN = 10
CORNER_HOLE_DIA = 6
CORNER_HOLE_CBORE_DIA = 10
CORNER_HOLE_CBORE_DEPTH = 2
POCKET_TOP_LENGTH = 30
POCKET_TOP_WIDTH = 20
POCKET_BOTTOM_LENGTH = 10
POCKET_BOTTOM_WIDTH = 6
POCKET_DEPTH = 20
M8_DIA = 8
M8_DEPTH = 12
CHAMFER_DIST = 1
RIB_HEIGHT = 3
RIB_THICKNESS = 4
RIB_SPACING = 20
SLOT_LENGTH = 30
SLOT_WIDTH = 5
SLOT_CENTER_Y = BASE_WIDTH / 2 - EDGE_MARGIN - SLOT_WIDTH / 2

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, angle=30)
pocket_bottom = s3d.at(s3d.rect(POCKET_BOTTOM_LENGTH, POCKET_BOTTOM_WIDTH), z=BASE_THICKNESS - POCKET_DEPTH)
pocket_top = s3d.at(s3d.rect(POCKET_TOP_LENGTH, POCKET_TOP_WIDTH), z=BASE_THICKNESS)
pocket = s3d.loft("Pocket", pocket_bottom, pocket_top)
s3d.cut(base, pocket)
rib = s3d.box("Rib", BASE_LENGTH - 2 * EDGE_MARGIN, RIB_THICKNESS, RIB_HEIGHT)
rib_left = s3d.at(s3d.copy(rib), x=-RIB_SPACING / 2)
rib_right = s3d.at(rib, x=RIB_SPACING / 2)
s3d.join(base, rib_left, rib_right)
slot = s3d.at(s3d.box("Slot", SLOT_LENGTH, SLOT_WIDTH, BASE_THICKNESS), y=SLOT_CENTER_Y)
s3d.cut(base, slot)
s3d.hole(base, M8_DIA, on=(0, 0), depth=M8_DEPTH)
