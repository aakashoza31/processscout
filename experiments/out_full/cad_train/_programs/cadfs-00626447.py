import sand3d as s3d
OUTER_SIZE = 25.4
WALL_OFFSET = 3.175
EXTRUSION_DEPTH = 207.01
OUTER = s3d.rect(OUTER_SIZE, OUTER_SIZE)
INNER = s3d.rect(OUTER_SIZE - 2 * WALL_OFFSET, OUTER_SIZE - 2 * WALL_OFFSET)
tube = s3d.extrude("RectangularTube", OUTER, EXTRUSION_DEPTH)
s3d.cut(tube, s3d.extrude("inner tool", INNER, EXTRUSION_DEPTH))