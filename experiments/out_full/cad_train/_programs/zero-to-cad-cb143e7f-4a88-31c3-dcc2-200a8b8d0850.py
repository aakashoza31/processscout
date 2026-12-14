import sand3d as s3d

BRACKET_WIDTH = 70.0
BRACKET_HEIGHT = 50.0
BRACKET_THICKNESS = 8.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_SPACING = 12.0
RIB_CUT_DEPTH = 4.0
HOLE_DIAMETER = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

half_w = BRACKET_WIDTH / 2
half_h = BRACKET_HEIGHT / 2
half_tab = TAB_WIDTH / 2

base = s3d.extrude("bracket", s3d.poly([(-half_w, -half_h - 6), (half_w, -half_h - 6), (half_w, half_h - 6), (half_tab, half_h - 6), (half_tab, half_h + TAB_HEIGHT - 6), (-half_tab, half_h + TAB_HEIGHT - 6), (-half_tab, half_h - 6), (-half_w, half_h - 6)]), BRACKET_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.chamfer(base, CHAMFER_DISTANCE, angle=20)

ribs = s3d.grid(4, 1, RIB_SPACING).move(x=-5, y=-6)
pocket_tool = s3d.extrude("rib pocket", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_CUT_DEPTH + BRACKET_THICKNESS)
pocket_tool = s3d.at(pocket_tool, z=BRACKET_THICKNESS - RIB_CUT_DEPTH / 2)
pockets = s3d.at(pocket_tool, on=ribs)
s3d.cut(base, pockets)
s3d.hole(base, HOLE_DIAMETER, on=(0, 0))