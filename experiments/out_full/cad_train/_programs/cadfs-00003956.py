import sand3d as s3d

DIAMETER = 10.0
LENGTH = 100.0
CHAMFER_WIDTH = 1.5

body = s3d.cylinder("ChamferedCylinder", DIAMETER, LENGTH)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top bottom")