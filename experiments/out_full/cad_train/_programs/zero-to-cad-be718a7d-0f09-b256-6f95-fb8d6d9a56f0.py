import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 25.0
DEPTH = 40.0
WALL_THICKNESS = 5.0
TOP_FILLET_RADIUS = 3.0
BOTTOM_CHAMFER = 1.0
BOSS_RADIUS = 28.0
BOSS_HEIGHT = 20.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 10.0

profile = s3d.poly([(0, 0), (OUTER_RADIUS - BOTTOM_CHAMFER, 0), (OUTER_RADIUS, BOTTOM_CHAMFER), (OUTER_RADIUS, DEPTH - TOP_FILLET_RADIUS), s3d.arc(center=(OUTER_RADIUS - TOP_FILLET_RADIUS, DEPTH - TOP_FILLET_RADIUS), r=TOP_FILLET_RADIUS, start=0, end=90), (0, DEPTH)])
body = s3d.revolve("SocketBody", profile)
body = s3d.cut(body, s3d.at(s3d.cylinder("InnerCavity", INNER_RADIUS * 2, DEPTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BOSS_HEIGHT / 2 + 0.5)
body = s3d.join(body, boss)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=HOLE_OFFSET).move(z=DEPTH))