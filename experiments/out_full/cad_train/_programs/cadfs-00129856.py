import sand3d as s3d
LENGTH = 10.0
HEIGHT = 3.0
DEPTH = 3.0
CHAMFER_WIDTH = 0.4
block = s3d.box("ParametricChamferedBlock", LENGTH, HEIGHT, DEPTH)
s3d.chamfer(block, CHAMFER_WIDTH, edges="top")
s3d.chamfer(block, CHAMFER_WIDTH, edges="side")