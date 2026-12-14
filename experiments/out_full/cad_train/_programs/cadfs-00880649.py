import sand3d as s3d

LENGTH = 38.1
WIDTH = 33.02
DEPTH = 25.4
CHAMFER = 5.08

part = s3d.box("ChamferedPart", LENGTH, WIDTH, DEPTH)
s3d.chamfer(part, CHAMFER)