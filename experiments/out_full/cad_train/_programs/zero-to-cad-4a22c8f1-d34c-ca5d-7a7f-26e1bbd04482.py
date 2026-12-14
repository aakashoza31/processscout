import sand3d as s3d
OUTER_RADIUS = 40
INNER_RADIUS = 30
SOCKET_HEIGHT = 20
CORNER_FILLET = 2
BOSS_RADIUS = 10
BOSS_HEIGHT = 15
HOLE_DIAMETER = 4
HOLE_DEPTH = 8

body = s3d.extrude("SocketBody", s3d.polygon(8, OUTER_RADIUS * 2), SOCKET_HEIGHT)
s3d.fillet(body, CORNER_FILLET, edges="side")
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=SOCKET_HEIGHT)
s3d.hole(boss, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(3, BOSS_RADIUS * 0.6).move(z=SOCKET_HEIGHT + BOSS_HEIGHT))