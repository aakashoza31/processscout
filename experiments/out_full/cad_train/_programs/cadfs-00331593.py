import sand3d as s3d
SIDE_LENGTH = 120
HEIGHT = 35
WALL_THICKNESS = 2.5
shell = s3d.extrude("OpenShell", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), HEIGHT)
s3d.pocket(shell, s3d.rect(SIDE_LENGTH - 2 * WALL_THICKNESS, SIDE_LENGTH - 2 * WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=shell.face("top"))