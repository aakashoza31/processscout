import sand3d as s3d

SIDE_LENGTH = 69
EXTRUSION_DEPTH = 16
WALL_THICKNESS = 3

tray = s3d.extrude("tray", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), EXTRUSION_DEPTH)
s3d.pocket(tray, s3d.rect(SIDE_LENGTH - 2 * WALL_THICKNESS, SIDE_LENGTH - 2 * WALL_THICKNESS), depth=EXTRUSION_DEPTH - WALL_THICKNESS, on=tray.face("top"))