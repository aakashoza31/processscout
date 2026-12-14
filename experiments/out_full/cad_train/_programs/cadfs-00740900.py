import sand3d as s3d

LENGTH = 76.75
WIDTH = 21.5
WALL_THICKNESS = 2.5
EXTRUSION_DEPTH = 21.5
OFFSET_DISTANCE = 25.0

outer = s3d.extrude("Tub outer", s3d.rect(LENGTH, WIDTH), EXTRUSION_DEPTH)
inner = s3d.at(s3d.extrude("Tub cavity", s3d.rect(LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS), EXTRUSION_DEPTH - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
