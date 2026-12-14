import sand3d as s3d

SQUARE_SIDE = 533.4
EXTRUSION_DEPTH = 25.4
CHAMFER_WIDTH = 25.4

plate = s3d.extrude("ChamferedSquare", s3d.rect(SQUARE_SIDE - 2 * CHAMFER_WIDTH, SQUARE_SIDE - 2 * CHAMFER_WIDTH), CHAMFER_WIDTH, taper=-45)
