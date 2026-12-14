import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 45.0
HEIGHT = 8.0
SHELL_THICKNESS = 1.5
CUTOUT_WIDTH = 5.0
CUTOUT_HEIGHT = 30.0
CUTOUT_OFFSET_FROM_CENTER = 0.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
FILLET_RADIUS = 0.8

cut_depth = SHELL_THICKNESS + 0.2
shell = s3d.box("shell", OVERALL_LENGTH, OVERALL_WIDTH, HEIGHT)
cavity = s3d.box("cavity", OVERALL_LENGTH - 2 * SHELL_THICKNESS, OVERALL_WIDTH - 2 * SHELL_THICKNESS, HEIGHT - 2 * SHELL_THICKNESS)
shell = s3d.cut(shell, s3d.at(cavity, z=SHELL_THICKNESS))
cutout = s3d.box("cutout", cut_depth, CUTOUT_WIDTH, CUTOUT_HEIGHT)
shell = s3d.cut(shell, s3d.at(cutout, x=OVERALL_LENGTH / 2 - cut_depth / 2, y=CUTOUT_OFFSET_FROM_CENTER, z=-CUTOUT_HEIGHT / 2))
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, x=-OVERALL_LENGTH / 2 - BOSS_HEIGHT, z=HEIGHT / 2, ry=90)
shell = s3d.join(shell, boss)