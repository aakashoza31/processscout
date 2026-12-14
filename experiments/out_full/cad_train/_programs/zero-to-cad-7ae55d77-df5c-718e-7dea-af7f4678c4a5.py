import sand3d as s3d

SHELL_OUTER_DIAMETER = 80.0
SHELL_HEIGHT = 60.0
SHELL_THICKNESS = 3.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 20.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 5.0

body = s3d.cylinder("shell", SHELL_OUTER_DIAMETER, SHELL_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=SHELL_HEIGHT)
s3d.join(body, boss)
s3d.fillet(body, FILLET_RADIUS, edges="all")
cavity = s3d.at(s3d.cylinder("cavity", SHELL_OUTER_DIAMETER - 2 * SHELL_THICKNESS, SHELL_HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER)