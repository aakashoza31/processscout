import sand3d as s3d

OUTER_RADIUS = 62.02
WALL_THICKNESS = 1
EXTRUSION_DEPTH = 144.9

shell = s3d.cylinder("Shell", 2 * OUTER_RADIUS, EXTRUSION_DEPTH)
s3d.hole(shell, 2 * (OUTER_RADIUS - WALL_THICKNESS), depth=EXTRUSION_DEPTH - WALL_THICKNESS, on=shell.face("top"))
