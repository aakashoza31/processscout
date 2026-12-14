import sand3d as s3d

SOCKET_OUTER_RADIUS = 30
SOCKET_HEIGHT = 20
TAB_WIDTH = 10
TAB_DEPTH = 5
INNER_BORE_RADIUS = 10
CHAMFER_DISTANCE = 2

body = s3d.at(s3d.cylinder("socket", 2 * SOCKET_OUTER_RADIUS, SOCKET_HEIGHT), x=-TAB_WIDTH / 4)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_DEPTH, SOCKET_HEIGHT), x=SOCKET_OUTER_RADIUS - TAB_WIDTH / 4)
s3d.join(body, tab)
s3d.hole(body, 2 * INNER_BORE_RADIUS)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side")