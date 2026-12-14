import sand3d as s3d

LENGTH = 10
WIDTH = 5
HEIGHT = 2
CHAMFER_LENGTH = 0.5
CHAMFER_LENGTH2 = 0.2887

box = s3d.box("ChamferedBox", LENGTH, WIDTH, HEIGHT)
s3d.chamfer(box, CHAMFER_LENGTH)
