import sand3d as s3d
LENGTH = 68.0
WIDTH = 45.0
HEIGHT = 29.5
CORNER_RADIUS = 15.0
WALL_THICKNESS = 1.25
BOTTOM_THICKNESS = 0.9
shell = s3d.extrude("Rounded shell", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), HEIGHT)
cavity = s3d.extrude("cavity", s3d.rect(LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, r=CORNER_RADIUS - WALL_THICKNESS), HEIGHT - BOTTOM_THICKNESS)
s3d.at(cavity, z=BOTTOM_THICKNESS)
s3d.cut(shell, cavity)