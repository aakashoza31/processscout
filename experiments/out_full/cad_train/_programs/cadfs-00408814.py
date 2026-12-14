import sand3d as s3d

SQUARE_SIDE = 20.0
EXTRUSION_DEPTH = 417.0

s3d.extrude("ExtrudedSquare", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), EXTRUSION_DEPTH)