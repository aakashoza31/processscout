import sand3d as s3d

OUTER_HALF_WIDTH = 25
INNER_HALF_WIDTH = 22
EXTRUSION_DEPTH = 40

frame = s3d.extrude("rectangular_frame", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH), EXTRUSION_DEPTH)
s3d.pocket(frame, s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH), depth=EXTRUSION_DEPTH)