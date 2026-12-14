import sand3d as s3d

SQUARE_SIDE = 45
EXTRUSION_DEPTH = 5

square = s3d.extrude("ExtrudedSquare", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), EXTRUSION_DEPTH)