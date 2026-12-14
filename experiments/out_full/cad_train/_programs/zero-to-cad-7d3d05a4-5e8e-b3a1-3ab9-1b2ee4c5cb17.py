import sand3d as s3d
OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
CENTER_HOLE_DIA = 10.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
PIN_DIAMETER = 5.0
PIN_HEIGHT = 6.0
PIN_CENTER_RADIUS = 30.0
FILLET_RADIUS = 2.0
body = s3d.cylinder("Body", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, CENTER_HOLE_DIA)
boss_center_x = OUTER_DIAMETER / 2 - WALL_THICKNESS - BOSS_DIAMETER / 2 - 1
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_center_x)
s3d.join(body, boss)
pins = s3d.at(s3d.cylinder("Pin", PIN_DIAMETER, PIN_HEIGHT), on=s3d.ring(4, PIN_CENTER_RADIUS), z=HEIGHT)
s3d.join(body, pins)