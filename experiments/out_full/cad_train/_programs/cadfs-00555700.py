import sand3d as s3d

OUTER_WIDTH = 15.0
WALL_THICKNESS = 1.0
EXTRUSION_DEPTH = 85.5
OFFSET_DISTANCE = 25.0

shell = s3d.box("SquareShell", OUTER_WIDTH, OUTER_WIDTH, EXTRUSION_DEPTH)
shell = s3d.at(shell, z=0)
s3d.pocket(shell, s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS), depth=EXTRUSION_DEPTH - WALL_THICKNESS, on=shell.face("top"))