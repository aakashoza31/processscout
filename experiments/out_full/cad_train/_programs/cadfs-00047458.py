import sand3d as s3d

WIDTH = 254.0
HEIGHT = 254.0
DEPTH = 31.75
WALL = 5.08
CHAMFER = 1.27
FILLET_RADIUS = 6.35

shell = s3d.box("shelled_rectangle", WIDTH, DEPTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", WIDTH - 2 * WALL, DEPTH - WALL, HEIGHT - 2 * WALL), y=WALL / 2, z=WALL)
shell = s3d.cut(shell, cavity)
shell = s3d.chamfer(shell, CHAMFER, angle=29)