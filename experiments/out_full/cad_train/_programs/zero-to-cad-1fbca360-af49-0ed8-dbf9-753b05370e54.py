import sand3d as s3d

LENGTH = 10
WIDTH = 5
HEIGHT = 5
CHAMFER_SIZE = 0.5

part = s3d.box("ChamferedBox", LENGTH, WIDTH, HEIGHT)
s3d.chamfer(part, CHAMFER_SIZE)
