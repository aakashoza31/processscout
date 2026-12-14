import sand3d as s3d

WIDTH = 20
DEPTH = 20
HEIGHT = 5
CHAMFER_SIZE = 1

body = s3d.extrude("ChamferedBox", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="side", angle=45)
