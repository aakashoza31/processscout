import sand3d as s3d

HALF_WIDTH = 129.54
HALF_HEIGHT = 279.4
WIDTH = 2 * HALF_WIDTH
HEIGHT = 2 * HALF_HEIGHT
DEPTH = 19.05
CHAMFER_WIDTH = 3.175

plate = s3d.extrude("ChamferedPlate", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.chamfer(plate, CHAMFER_WIDTH)