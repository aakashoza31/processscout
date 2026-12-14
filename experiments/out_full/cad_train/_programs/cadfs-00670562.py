import sand3d as s3d

OUTER_HALF_WIDTH = 225
EXTRUSION_DEPTH = 500

block = s3d.extrude("ExtrudedSquare", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH), EXTRUSION_DEPTH)
