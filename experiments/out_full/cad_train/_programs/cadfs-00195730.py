import sand3d as s3d

SIDE = 12.7
LENGTH = 50.8
CHAMFER_WIDTH = 0.635

part = s3d.extrude("Chamfered square prism", s3d.rect(SIDE, SIDE), LENGTH)
s3d.chamfer(part, CHAMFER_WIDTH, edges="side")