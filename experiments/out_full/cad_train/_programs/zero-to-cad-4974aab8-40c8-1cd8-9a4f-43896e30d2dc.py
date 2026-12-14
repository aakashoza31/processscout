import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
TAB_LENGTH = LEAF_LENGTH * 0.2
TAB_WIDTH = 10.0
TAB_SNAP_DEPTH = 2.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = LEAF_LENGTH * 0.6
SLOT_ANGLE = 45.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_DEPTH = LEAF_THICKNESS - 1.0
CHAMFER_SIZE = 0.5
EDGE_MARGIN = 5.0
RIB_THICKNESS = 2.0
RIB_WIDTH = LEAF_WIDTH - 2 * EDGE_MARGIN
RIB_LENGTH = LEAF_LENGTH * 0.1
RIB_SPACING = LEAF_LENGTH / 4.0

base = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
tab = s3d.at(s3d.extrude("Tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), LEAF_THICKNESS), y=LEAF_WIDTH / 2 + TAB_WIDTH / 2)
s3d.join(base, tab)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
s3d.pocket(base, s3d.rect(TAB_LENGTH - 2, TAB_WIDTH - 2), depth=TAB_SNAP_DEPTH, on=s3d.Frame((0, LEAF_WIDTH / 2 + 1, LEAF_THICKNESS)))
slot = s3d.at(s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), LEAF_THICKNESS + LEAF_THICKNESS), z=-LEAF_THICKNESS / 2, rz=SLOT_ANGLE)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING).move(y=-LEAF_WIDTH / 2 + EDGE_MARGIN).offset(LEAF_THICKNESS - HOLE_DEPTH))
ribs = s3d.at(s3d.extrude("underside recess", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_THICKNESS), x=0)
s3d.cut(base, s3d.at(ribs, x=-LEAF_LENGTH / 4), s3d.at(s3d.copy(ribs), x=0), s3d.at(s3d.copy(ribs), x=LEAF_LENGTH / 4))