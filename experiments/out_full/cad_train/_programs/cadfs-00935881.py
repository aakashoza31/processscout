import sand3d as s3d

OUTER_WIDTH = 90.0
OUTER_DEPTH = 70.0
WALL_THICKNESS = 1.5
WALL_HEIGHT = 25.0
BOSS_RADIUS = 3.1
BOSS_HOLE_RADIUS = 1.025
BOSS_HEIGHT = 5.0
BOSS_X_SPAN = 58.0
BOSS_Y_SPAN = 49.0

tray = s3d.box("Tray", OUTER_WIDTH, OUTER_DEPTH, WALL_THICKNESS)
walls = s3d.extrude("Walls", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), WALL_HEIGHT - WALL_THICKNESS)
walls = s3d.at(walls, z=WALL_THICKNESS)
inner = s3d.box("Interior", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, WALL_HEIGHT)
inner = s3d.at(inner, z=WALL_THICKNESS)
s3d.cut(walls, inner)
s3d.join(tray, walls)

bosses = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=WALL_THICKNESS)
bosses = s3d.at(bosses, on=s3d.grid(2, 2, BOSS_X_SPAN, BOSS_Y_SPAN))
s3d.join(tray, bosses)
s3d.hole(tray, 2 * BOSS_HOLE_RADIUS, depth=WALL_THICKNESS + BOSS_HEIGHT, on=s3d.grid(2, 2, BOSS_X_SPAN, BOSS_Y_SPAN))