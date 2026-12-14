import sand3d as s3d
SIDE = 10.0
LENGTH = 704.0
CHAMFER_WIDTH = 10.0
bar = s3d.extrude("ExtrudedChamferedSquare", s3d.rect(SIDE, SIDE), LENGTH)
s3d.chamfer(bar, CHAMFER_WIDTH, edges="all", angle=45)