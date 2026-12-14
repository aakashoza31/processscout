import sand3d as s3d

WIDTH = 406.4
DEPTH = 330.2
EXTRUSION_DEPTH = 304.8
EXTRUSION_OFFSET = 25.4
WALL_THICKNESS = 6.35

outer = s3d.box("ShelledRectangularBody", WIDTH, DEPTH, EXTRUSION_DEPTH)
outer = s3d.at(outer, z=EXTRUSION_OFFSET)
inner_width = WIDTH - WALL_THICKNESS
inner_depth = DEPTH - 2 * WALL_THICKNESS
inner_height = EXTRUSION_DEPTH - 2 * WALL_THICKNESS
cavity_length = inner_width + WALL_THICKNESS
cavity_center_x = -WIDTH / 2 + cavity_length / 2
cavity = s3d.box("ShellCavity", cavity_length, inner_depth, inner_height)
cavity = s3d.at(cavity, x=cavity_center_x, z=EXTRUSION_OFFSET + WALL_THICKNESS)
s3d.cut(outer, cavity)