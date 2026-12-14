import sand3d as s3d

SOCKET_WIDTH = 80.0
SOCKET_DEPTH = 80.0
SOCKET_HEIGHT = 20.0
WALL_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 25.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
RIB_SPACING = 20.0

body = s3d.extrude("socket_body", s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH, chamfer=CHAMFER_SIZE), SOCKET_HEIGHT)
body = s3d.at(body, y=-15)
inner = s3d.extrude("socket_void", s3d.rect(SOCKET_WIDTH - 2 * WALL_THICKNESS, SOCKET_DEPTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), SOCKET_HEIGHT)
inner = s3d.at(inner, y=-15)
s3d.cut(body, inner)
boss = s3d.at(s3d.cylinder("central_boss", BOSS_DIAMETER, BOSS_HEIGHT), y=-15)
s3d.join(body, boss)
rib_depth = SOCKET_DEPTH - 2 * WALL_THICKNESS
rib = s3d.box("interior_rib", RIB_WIDTH, rib_depth, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(4, 1, RIB_SPACING).move(x=5, y=20))
s3d.join(body, ribs)