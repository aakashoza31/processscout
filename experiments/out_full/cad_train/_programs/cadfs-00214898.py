import sand3d as s3d

HALF_SIDE = 325
SIDE = 2 * HALF_SIDE
EXTRUSION_DEPTH = 800

part = s3d.extrude("ExtrudedSquare", s3d.rect(SIDE, SIDE), EXTRUSION_DEPTH)