import sand3d as s3d

LENGTH = 20
WIDTH = 20
HEIGHT = 20
THICKNESS = 1

shell = s3d.box("OpenBoxShell", LENGTH, WIDTH, HEIGHT)
s3d.pocket(shell, s3d.rect(LENGTH - 2 * THICKNESS, WIDTH - 2 * THICKNESS), depth=HEIGHT - THICKNESS, on=shell.face("top"))