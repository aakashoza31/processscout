import sand3d as s3d

STRAP_LENGTH = 80.0
STRAP_WIDTH = 20.0
MATERIAL_THICKNESS = 4.0
TAB_LENGTH = 15.0
TAB_WIDTH = 10.0
TAB_HOLE_DIAMETER = 3.0
TAB_HOLE_OFFSET = 4.0
BLIND_HOLE_DIAMETER = 4.0
BLIND_HOLE_DEPTH = 2.5
CHAMFER_SIZE = 0.5
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
TAB_CENTER_Y = STRAP_WIDTH / 2 + TAB_WIDTH / 2

strap = s3d.extrude("strap", s3d.rect(STRAP_LENGTH, STRAP_WIDTH), MATERIAL_THICKNESS)
tabs = s3d.at(s3d.extrude("tabs", s3d.rect(TAB_LENGTH, TAB_WIDTH), MATERIAL_THICKNESS), y=TAB_CENTER_Y)
tab_other = s3d.transform(s3d.copy(tabs), mirror="y")
s3d.join(strap, tabs, tab_other)
s3d.pocket(strap, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=MATERIAL_THICKNESS)
s3d.chamfer(strap, CHAMFER_SIZE, edges="side")
s3d.chamfer(strap, CHAMFER_SIZE, edges="top")