import sand3d as s3d

OUTER_WIDTH = 1524.0
OUTER_DEPTH = 1219.2
BODY_DEPTH = 50.8
SHELL_THICKNESS = 4.7625
HOLE_RADIUS = 355.55

tray = s3d.box("Tray", OUTER_WIDTH, OUTER_DEPTH, BODY_DEPTH)
s3d.pocket(tray, s3d.rect(OUTER_WIDTH - 2 * SHELL_THICKNESS, OUTER_DEPTH - 2 * SHELL_THICKNESS), depth=BODY_DEPTH / 2 - SHELL_THICKNESS / 2, on=tray.face("top"))
s3d.hole(tray, 2 * HOLE_RADIUS, depth=SHELL_THICKNESS * 2, on=tray.face("bottom"))