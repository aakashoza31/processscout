import sand3d as s3d

BASE_RADIUS = 10.0
BASE_HEIGHT = 6.0
BOSS_RADIUS = 7.0
BOSS_HEIGHT = 6.0
SOCKET_RADIUS = 3.75
SOCKET_DEPTH = 4.0
EDGE_FILLET_RADIUS = 1.0

base = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_HEIGHT)
part = s3d.join(base, boss)
cutter = s3d.at(s3d.extrude("socket cutter", s3d.polygon(6, SOCKET_RADIUS * 2), SOCKET_DEPTH + 1), z=BASE_HEIGHT + BOSS_HEIGHT - SOCKET_DEPTH, rz=90)
part = s3d.cut(part, cutter)
part = s3d.fillet(part, EDGE_FILLET_RADIUS, edges=["bottom", "Part.top", "boss.top"] )