import sand3d as s3d
SIDE_LENGTH = 50
DEPTH = 20
CHAMFER_WIDTH = 6
block = s3d.extrude("ChamferedBlock", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), DEPTH)
s3d.transform(block, z=DEPTH)
s3d.chamfer(block, CHAMFER_WIDTH, edges="top side")