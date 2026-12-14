import sand3d as s3d

BLOCK_WIDTH = 80.0
BLOCK_DEPTH = 60.0
BLOCK_HEIGHT = 20.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 10.0
HOLE_DIAMETER = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0

body = s3d.box("main body", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
tab = s3d.at(s3d.box("side tab", TAB_WIDTH, BLOCK_DEPTH, TAB_HEIGHT), x=BLOCK_WIDTH / 2 + TAB_WIDTH / 2, z=BLOCK_HEIGHT / 2 - TAB_HEIGHT / 2)
s3d.join(body, tab)
s3d.pocket(body, s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH), depth=SOCKET_HEIGHT, on=body.face("bottom"))
s3d.hole(body, HOLE_DIAMETER)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")