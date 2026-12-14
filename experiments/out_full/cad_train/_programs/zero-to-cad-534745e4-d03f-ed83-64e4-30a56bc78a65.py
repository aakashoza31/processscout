import sand3d as s3d
OUTER_DIA = 70.0
WALL_THICKNESS = 5.0
LENGTH = 60.0
INNER_RADIUS_START = OUTER_DIA / 2 - WALL_THICKNESS - 2.0
INNER_RADIUS_END = INNER_RADIUS_START - 5.0
GROOVE_DEPTH = 1.0
GROOVE_WIDTH = 3.0
GROOVE_SPACING = 8.0
GROOVE_START_OFFSET = 10.0
CHAMFER = 0.5
TAB_WIDTH = 6.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 2.0
BEARING_HOLE_DIA = 10.0

body = s3d.cylinder("body", OUTER_DIA, LENGTH)
s3d.chamfer(body, CHAMFER, edges="top bottom", angle=45)
interior = s3d.cone("tapered interior", INNER_RADIUS_START * 2, LENGTH + WALL_THICKNESS * 1.5, d2=INNER_RADIUS_END * 2)
s3d.at(interior, z=-WALL_THICKNESS)
s3d.cut(body, interior)

def tab(zpos):
    piece = s3d.box("tab", TAB_THICKNESS, TAB_HEIGHT, TAB_WIDTH)
    return s3d.at(piece, x=OUTER_DIA / 2 - TAB_THICKNESS / 2, z=zpos + TAB_HEIGHT / 2)

s3d.join(body, [tab(10.0), tab(30.0), tab(50.0)])
s3d.chamfer(body, CHAMFER, angle=45)