import sand3d as s3d

LENGTH = 500.0
WIDTH = 220.0
DEPTH = 22.0
CHAMFER_WIDTH = 22.0

plate = s3d.extrude("ChamferedPlate", s3d.rect(LENGTH - 2 * CHAMFER_WIDTH, WIDTH - 2 * CHAMFER_WIDTH), DEPTH, taper=-45)