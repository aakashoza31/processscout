import sand3d as s3d

OUTER_RADIUS = 40
SHELL_THICKNESS = 4
COVER_HEIGHT = 40
BASE_THICKNESS = SHELL_THICKNESS
BOSS_HEIGHT = 12
LATCH_WIDTH = 12
LATCH_HEIGHT = 8
LATCH_THICKNESS = 2
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 0.5

inner_radius = OUTER_RADIUS - SHELL_THICKNESS
boss_radius = inner_radius + 2
latch_offset = OUTER_RADIUS - LATCH_THICKNESS / 2

shell = s3d.cylinder("shell", OUTER_RADIUS * 2, COVER_HEIGHT)
s3d.pocket(shell, s3d.circle(inner_radius * 2), depth=COVER_HEIGHT - BASE_THICKNESS, on=shell.face("top"))
boss = s3d.cylinder("boss", boss_radius * 2, BOSS_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS)
s3d.at(boss, z=BASE_THICKNESS)
s3d.join(shell, boss)
latch = s3d.box("latch", LATCH_WIDTH, LATCH_THICKNESS, LATCH_HEIGHT)
s3d.chamfer(latch, CHAMFER_SIZE)
s3d.at(latch, x=latch_offset, y=-LATCH_THICKNESS / 2, z=COVER_HEIGHT - LATCH_HEIGHT)
s3d.join(shell, latch)