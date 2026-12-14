import sand3d as s3d

SQUARE_SIDE = 65.0
EXTRUSION_DEPTH = 5.0
EXTRUSION_OFFSET = 25.4

plate = s3d.at(s3d.extrude("ExtrudedSquare", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), EXTRUSION_DEPTH), z=0)