import sand3d as s3d

OUTER_WIDTH = 25
INNER_OFFSET = 2
INNER_WIDTH = OUTER_WIDTH - 2 * INNER_OFFSET
EXTRUSION_DEPTH = 250

tube = s3d.extrude("SquareTube", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), EXTRUSION_DEPTH)
inner = s3d.extrude("inner opening", s3d.rect(INNER_WIDTH, INNER_WIDTH), EXTRUSION_DEPTH)
s3d.cut(tube, inner)