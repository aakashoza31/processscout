import sand3d as s3d
WIDTH = 69
DEPTH = 69
HEIGHT = 53
WALL_THICKNESS = 3
INNER_WIDTH = WIDTH - 2 * WALL_THICKNESS
INNER_DEPTH = DEPTH - 2 * WALL_THICKNESS
shell = s3d.box("OpenShell", WIDTH, DEPTH, HEIGHT)
s3d.pocket(shell, s3d.rect(INNER_WIDTH, INNER_DEPTH), depth=HEIGHT - WALL_THICKNESS, on=shell.face("top"))