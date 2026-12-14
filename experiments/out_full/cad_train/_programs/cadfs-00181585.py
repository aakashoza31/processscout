import sand3d as s3d
OUTER_HALF_WIDTH = 38.1
LENGTH = 914.4
WALL_THICKNESS = 2.54
outer_width = 2 * OUTER_HALF_WIDTH
inner_width = outer_width - 2 * WALL_THICKNESS
shell = s3d.extrude("square_shell", s3d.rect(outer_width, outer_width), LENGTH)
s3d.pocket(shell, s3d.rect(inner_width, inner_width), depth=LENGTH - WALL_THICKNESS, on=shell.face("top"))