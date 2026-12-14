import sand3d as s3d

OUTER_DIAMETER = 50
CLAMP_LENGTH = 80
SHELL_THICKNESS = 3
BOLT_DIAMETER = 8
BOLT_HEAD_DIAMETER = 14
BOLT_HEAD_DEPTH = 5
FILLET_RADIUS = 2
BOSS_RADIUS = 6
BOSS_HEIGHT = 20
BOSS_SPACING = 30

body = s3d.cylinder("Clamp", OUTER_DIAMETER, CLAMP_LENGTH)
body = s3d.at(body, x=-BOSS_RADIUS / 2)
cavity = s3d.cylinder("Inner cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, CLAMP_LENGTH - 2 * SHELL_THICKNESS)
cavity = s3d.at(cavity, x=-BOSS_RADIUS / 2, z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.hole(body, BOLT_DIAMETER, on=body.face("top"), cbore=(BOLT_HEAD_DIAMETER, BOLT_HEAD_DEPTH))
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
bosses = s3d.at(boss, x=OUTER_DIAMETER / 2 - BOSS_RADIUS / 2, on=[s3d.Frame((0, 0, BOSS_SPACING / 2)), s3d.Frame((0, 0, 3 * BOSS_SPACING / 2))])
s3d.join(body, bosses)