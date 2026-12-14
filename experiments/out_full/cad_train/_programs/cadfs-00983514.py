import sand3d as s3d

WIDTH = 165.1
HEIGHT = 165.1
THICKNESS = 12.7
CHAMFER_WIDTH = 5.08

plate = s3d.extrude("ChamferedPlate", s3d.rect(WIDTH, HEIGHT), THICKNESS)
s3d.chamfer(plate, CHAMFER_WIDTH, edges="top")