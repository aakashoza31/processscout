import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 5.0
BASE_CHAMFER = 1.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 20.0
TAB_THICKNESS = 4.0
TAB_SPACING = 14.0
TAB_HOLE_DIAMETER = 3.0
TAB_FILLET = 1.0
TAB_COUNT = 5


def make_tab():
    tab = s3d.extrude("tab", s3d.poly([(0, 0), (TAB_WIDTH, 0), (TAB_WIDTH, TAB_HEIGHT - TAB_THICKNESS), (TAB_WIDTH / 2 + TAB_THICKNESS / 2, TAB_HEIGHT - TAB_THICKNESS), (TAB_WIDTH / 2 + TAB_THICKNESS / 2, TAB_HEIGHT), (TAB_WIDTH / 2 - TAB_THICKNESS / 2, TAB_HEIGHT), (TAB_WIDTH / 2 - TAB_THICKNESS / 2, TAB_HEIGHT - TAB_THICKNESS), (0, TAB_HEIGHT - TAB_THICKNESS)]), TAB_THICKNESS)
    s3d.fillet(tab, TAB_FILLET, edges="side")
    s3d.hole(tab, TAB_HOLE_DIAMETER, on=(TAB_WIDTH / 2, (TAB_HEIGHT - TAB_THICKNESS) / 2))
    return tab

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_THICKNESS)
tabs = s3d.at(make_tab(), on=s3d.grid(TAB_COUNT, 1, TAB_SPACING), z=BASE_THICKNESS)
s3d.join(base, tabs)
s3d.chamfer(base, BASE_CHAMFER, edges="side", angle=45)
