import sand3d as s3d

WIDTH = 1890
DEPTH = 2050
EXTRUSION_DEPTH = 2750
EXTRUSION_OFFSET = 25
SHELL_THICKNESS = 2.5

shell = s3d.extrude("ShelledRectangle", s3d.rect(WIDTH, DEPTH), EXTRUSION_DEPTH)
s3d.pocket(shell, s3d.rect(WIDTH - 2 * SHELL_THICKNESS, DEPTH - 2 * SHELL_THICKNESS), depth=EXTRUSION_DEPTH - SHELL_THICKNESS, on=shell.face("top"))
s3d.at(shell, z=EXTRUSION_OFFSET)