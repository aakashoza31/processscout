import sand3d as s3d

WIDTH = 100.0
DEPTH = 75.0
HEIGHT = 30.0
WALL_THICKNESS = 1.0

shell = s3d.box("open_box_shell", WIDTH, DEPTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
shell = s3d.cut(shell, cavity)
