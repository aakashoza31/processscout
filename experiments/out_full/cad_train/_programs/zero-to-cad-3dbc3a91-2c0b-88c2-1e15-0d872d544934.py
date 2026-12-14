import sand3d as s3d

WIDTH = 20
DEPTH = 10
HEIGHT = 5
CHAMFER_SIZE = 0.5

box = s3d.box("ChamferedBox", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(box, CHAMFER_SIZE)