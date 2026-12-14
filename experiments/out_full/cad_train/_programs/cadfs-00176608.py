import sand3d as s3d
SIDE_LENGTH = 25.4
CHAMFER_WIDTH = 2.54
block = s3d.box("ChamferedBlock", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH)
s3d.chamfer(block, CHAMFER_WIDTH, edges="bottom")
s3d.at(block, z=SIDE_LENGTH / 2)