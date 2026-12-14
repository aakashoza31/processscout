import sand3d as s3d
import math

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
OPENING_WIDTH = 40.0
OPENING_HEIGHT = 30.0
EDGE_CHAMFER = 1.0
COUNTERSINK_HEAD_DIA = 12.0
COUNTERSINK_HOLE_DIA = 6.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = 30.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 8.0
RIB_LENGTH = 30.0
TAB_LENGTH = 15.0
TAB_THICKNESS = 4.0

part = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), PLATE_THICKNESS + 2 * EDGE_CHAMFER)
s3d.at(opening, z=-EDGE_CHAMFER)
s3d.cut(part, opening)
s3d.chamfer(part, EDGE_CHAMFER, edges="side")
s3d.hole(part, COUNTERSINK_HOLE_DIA, depth=PLATE_THICKNESS + EDGE_CHAMFER, on=[(0, 0), (-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)], csk=(COUNTERSINK_HEAD_DIA, COUNTERSINK_ANGLE))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), x=OPENING_WIDTH / 2 + RIB_WIDTH / 2, z=-RIB_THICKNESS)
rib_pair = [ribs, s3d.transform(s3d.copy(ribs), mirror="x")]
s3d.join(part, rib_pair)
tabs = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_THICKNESS, PLATE_THICKNESS), x=OPENING_WIDTH / 2 + RIB_WIDTH + TAB_LENGTH / 2, z=-PLATE_THICKNESS)
tab_pair = [tabs, s3d.transform(s3d.copy(tabs), mirror="x")]
s3d.join(part, tab_pair)