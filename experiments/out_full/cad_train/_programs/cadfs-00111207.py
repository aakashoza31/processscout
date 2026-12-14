import sand3d as s3d

WIDTH = 76.2
HEIGHT = 76.2
LENGTH = 457.2
WALL_THICKNESS = 2.54

outer = s3d.box("ShelledExtrusion", WIDTH, HEIGHT, LENGTH)
inner_width = WIDTH - 2 * WALL_THICKNESS
inner_height = HEIGHT - 2 * WALL_THICKNESS
cavity_depth = LENGTH - WALL_THICKNESS + WALL_THICKNESS
cavity = s3d.at(s3d.box("ShellCavity", inner_width, inner_height, cavity_depth), z=WALL_THICKNESS)
s3d.cut(outer, cavity)