import sand3d as s3d

PART_WIDTH = 400.0
PART_DEPTH = 300.0
PART_HEIGHT = 25.0
SHELL_THICKNESS = 19.0
CHAMFER_WIDTH = 5.0
BOSS_CENTER_Y = -63.91
BOSS_RADIUS = 41.15
BOSS_HEIGHT = 138.92

tray = s3d.extrude("tray", s3d.rect(PART_WIDTH, PART_DEPTH), PART_HEIGHT)
s3d.pocket(tray, s3d.rect(PART_WIDTH - 2 * SHELL_THICKNESS, PART_DEPTH - 2 * SHELL_THICKNESS), depth=PART_HEIGHT - SHELL_THICKNESS, on=tray.face("top"))
s3d.chamfer(tray, CHAMFER_WIDTH, edges="top")
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), y=BOSS_CENTER_Y, z=SHELL_THICKNESS)
s3d.join(tray, boss)