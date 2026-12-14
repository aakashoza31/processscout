import sand3d as s3d

WIDTH = 320.0
HEIGHT = 540.0
DEPTH = 88.0
WALL_THICKNESS = 2.5

shell = s3d.box("OuterShell", WIDTH, DEPTH, HEIGHT)
s3d.pocket(shell, s3d.rect(WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS), depth=HEIGHT + 2 * WALL_THICKNESS, on=shell.face("top"))
s3d.transform(shell, z=DEPTH / 2, rx=90)