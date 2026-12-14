import sand3d as s3d

SQUARE_SIDE = 50.8
EXTRUSION_DEPTH = 3048

s3d.at(s3d.box("ExtrudedSquare", SQUARE_SIDE, SQUARE_SIDE, EXTRUSION_DEPTH), x=0, y=0)
