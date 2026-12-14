import sand3d as s3d
BAR_WIDTH = 80.0
BAR_DEPTH = 30.0
BAR_THICKNESS = 10.0
SOCKET_WIDTH = 20.0
SOCKET_DEPTH = 12.0
SOCKET_HEIGHT = 6.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
BOSS_POCKET_DEPTH = 6.0
EDGE_CHAMFER = 1.0
FILLET_RADIUS = 0.5

bar = s3d.box("FlatBarXMount", BAR_WIDTH, BAR_DEPTH, BAR_THICKNESS)
s3d.chamfer(bar, EDGE_CHAMFER, edges="bottom")
socket_tool = s3d.at(s3d.box("socket_tool", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT), x=-0.25 * BAR_WIDTH, z=-2)
s3d.cut(bar, socket_tool)
pocket_tool = s3d.at(s3d.cylinder("pocket_tool", BOSS_DIAMETER, BOSS_POCKET_DEPTH), x=0.3 * BAR_WIDTH, y=-0.2 * BAR_DEPTH, z=-2)
s3d.cut(bar, pocket_tool)