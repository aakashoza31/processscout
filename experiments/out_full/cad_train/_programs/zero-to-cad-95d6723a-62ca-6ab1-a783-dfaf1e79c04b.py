import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 3.0
BEAD_HEIGHT = 5.0
BEAD_EXTRA = 4.0
HOLE_DIAMETER = 10.0
HOLE_DEPTH = CAP_HEIGHT - 5.0
CHAMFER_SIZE = 1.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
TAB_THICKNESS = WALL_THICKNESS
TAB_COUNT = 4

r_outer = OUTER_DIAMETER / 2.0
r_bead_outer = (OUTER_DIAMETER + BEAD_EXTRA) / 2.0
r_outer_inner = r_outer - WALL_THICKNESS
cap = s3d.revolve("Cap", [(r_outer_inner, 0.0), (r_bead_outer, 0.0), (r_bead_outer, BEAD_HEIGHT), (r_outer, BEAD_HEIGHT), (r_outer, CAP_HEIGHT - CHAMFER_SIZE), (r_outer - CHAMFER_SIZE, CAP_HEIGHT), (r_outer_inner + CHAMFER_SIZE, CAP_HEIGHT), (r_outer_inner, CAP_HEIGHT - CHAMFER_SIZE)])
tabs = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), on=s3d.ring(TAB_COUNT, r_bead_outer + TAB_THICKNESS / 2.0), z=(CAP_HEIGHT - TAB_THICKNESS) / 2.0 + TAB_THICKNESS / 2.0)
s3d.join(cap, tabs)