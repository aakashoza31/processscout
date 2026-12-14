import sand3d as s3d

MAIN_RADIUS = 30.0
BLOCK_LENGTH = 60.0
WALL_THICKNESS = 5.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 3.0
HOLE_DIAMETER = 10.0
FILLET_RADIUS = 2.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 3.0
RIB_SPACING = 15.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_DEPTH = WALL_THICKNESS
TAB_SPACING = 20.0

BASE_HEIGHT = BLOCK_LENGTH + TAB_DEPTH
INNER_RADIUS = MAIN_RADIUS - WALL_THICKNESS
GROOVE_BOTTOM = BLOCK_LENGTH / 2 - GROOVE_WIDTH / 2
GROOVE_OUTER_RADIUS = INNER_RADIUS + GROOVE_DEPTH
RIB_WIDTH = WALL_THICKNESS / 2
RIB_DEPTH = WALL_THICKNESS / 2
TAB_SPACING_X = TAB_SPACING + TAB_WIDTH

body = s3d.cylinder("Body", MAIN_RADIUS * 2, BASE_HEIGHT)
cavity = s3d.cylinder("Cavity", INNER_RADIUS * 2, BLOCK_LENGTH + WALL_THICKNESS)
body = s3d.cut(body, s3d.at(cavity, z=-WALL_THICKNESS))
groove_outer = s3d.cylinder("Groove cutter", GROOVE_OUTER_RADIUS * 2, GROOVE_WIDTH)
groove_inner = s3d.cylinder("Groove core", INNER_RADIUS * 2, GROOVE_WIDTH + WALL_THICKNESS)
groove = s3d.cut(groove_outer, groove_inner)
groove = s3d.at(groove, z=GROOVE_BOTTOM)
body = s3d.cut(body, groove)

def rib_at(z):
    rib = s3d.box("Internal rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
    return s3d.at(rib, x=INNER_RADIUS + RIB_WIDTH / 2, y=-RIB_DEPTH / 2, z=z)

body = s3d.join(body, rib_at(RIB_HEIGHT / 2), rib_at(RIB_SPACING + RIB_HEIGHT / 2), rib_at(2 * RIB_SPACING + RIB_HEIGHT / 2))
tab = s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH)
tabs = s3d.at(tab, on=s3d.grid(2, 1, TAB_SPACING_X), z=BLOCK_LENGTH + TAB_DEPTH)
body = s3d.join(body, tabs)