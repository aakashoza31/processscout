import sand3d as s3d
import math

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 6.0
CENTRAL_HOLE_DIA = 12.0
WASHER_RECESS_DIA = 22.0
WASHER_RECESS_DEPTH = 2.0
TAB_LENGTH = 20.0
TAB_WIDTH = 12.0
TAB_ANGLE = 30.0
TAB_CHAMFER = 1.0

base = s3d.box("Leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
s3d.cut(base, s3d.at(s3d.box("Opening", LEAF_LENGTH * 0.4, LEAF_WIDTH * 0.6, LEAF_THICKNESS + 2.0), z=-1.0))

def make_tab(offset_x, direction):
    tab = s3d.box("Tab", TAB_LENGTH, TAB_WIDTH, LEAF_THICKNESS)
    s3d.chamfer(tab, TAB_CHAMFER, edges="side")
    return s3d.at(tab, x=offset_x, rx=0, ry=direction * TAB_ANGLE)

right_tab = make_tab(LEAF_LENGTH / 2 - TAB_LENGTH / 2, 1)
left_tab = make_tab(-LEAF_LENGTH / 2 + TAB_LENGTH / 2, -1)
s3d.join(base, right_tab, left_tab)