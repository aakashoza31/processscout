import sand3d as s3d

BOX_WIDTH = 80.0
BOX_DEPTH = 80.0
BOX_HEIGHT = 6.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 6.0
CHAMFER = 0.5

plate = s3d.extrude("ChamferedPlate", s3d.rect(BOX_WIDTH, BOX_DEPTH, chamfer=CHAMFER), BOX_HEIGHT)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH)
