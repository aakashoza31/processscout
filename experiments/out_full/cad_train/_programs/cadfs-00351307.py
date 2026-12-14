import sand3d as s3d

LENGTH = 100.0
WIDTH = 55.0
DEPTH = 50.0
WALL = 5.5
CHAMFER_WIDTH = 20.0

box = s3d.box("Hollow enclosure", LENGTH, WIDTH, DEPTH)
box = s3d.shell(box, WALL, open="top bottom")
box = s3d.chamfer(box, CHAMFER_WIDTH, edges="side", angle=1)