import sand3d as s3d

BOARD_LENGTH = 80.0
BOARD_WIDTH = 50.0
HOLDER_THICKNESS = 4.0
TAB_WIDTH = 12.0
TAB_THICKNESS = 6.0
TAB_HEIGHT = 20.0
SCREW_HOLE_DIA = 3.0
EDGE_CHAMFER = 0.5

holder = s3d.box("Board holder", BOARD_LENGTH, BOARD_WIDTH, HOLDER_THICKNESS)
tab = s3d.at(s3d.box("Spacer tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), z=HOLDER_THICKNESS)
s3d.join(holder, tab)
s3d.hole(holder, SCREW_HOLE_DIA, depth=HOLDER_THICKNESS + TAB_HEIGHT)
s3d.chamfer(holder, EDGE_CHAMFER, edges="top")