import sand3d as s3d
OUTER_LENGTH = 1219.2
OUTER_WIDTH = 863.6
DEPTH = 60.325
WALL_THICKNESS = 38.1
FILLET_RADIUS = 6.35

tray = s3d.extrude("Tray", s3d.rect(OUTER_LENGTH, OUTER_WIDTH), DEPTH)
s3d.pocket(tray, s3d.rect(OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS), DEPTH - WALL_THICKNESS, on=tray.face("top"))
s3d.fillet(tray, FILLET_RADIUS, edges="all")