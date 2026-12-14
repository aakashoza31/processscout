import sand3d as s3d

X_MIN = -48.41
X_MAX = 52.48
Y_MIN = -49.15
Y_MAX = 49.52
BODY_DEPTH = 53.98
BODY_CORNER_RADIUS = 25.4
BOSS_RADIUS = 32.54
BOSS_DEPTH = 39.0
BOSS_CHAMFER = 5.08
HOLE_DIAMETER = 25.4

body = s3d.extrude("Body", s3d.rect(X_MAX - X_MIN, Y_MAX - Y_MIN, r=BODY_CORNER_RADIUS), BODY_DEPTH)
body = s3d.at(body, x=(X_MIN + X_MAX) / 2, y=(Y_MIN + Y_MAX) / 2)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH)
boss = s3d.chamfer(boss, BOSS_CHAMFER, edges="top bottom")
boss = s3d.at(boss, z=-BOSS_DEPTH)
s3d.join(body, boss)
s3d.hole(body, HOLE_DIAMETER)