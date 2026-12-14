import sand3d as s3d
INNER_HALF_WIDTH = 78
OUTER_HALF_WIDTH = 80
EXTRUSION_DEPTH = 5
frame = s3d.extrude("Square frame", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH), EXTRUSION_DEPTH)
s3d.pocket(frame, s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH), depth=EXTRUSION_DEPTH)