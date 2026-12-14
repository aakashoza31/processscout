import sand3d as s3d

WIDTH = 30
DEPTH = 30
HEIGHT = 10
CHAMFER = 1

part = s3d.box("part", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(part, CHAMFER)