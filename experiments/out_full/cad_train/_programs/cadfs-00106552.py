import sand3d as s3d

WIDTH = 50
HEIGHT = 25
DEPTH = 150
CHAMFER_WIDTH = 1
CHAMFER_SEGMENTS = 1

part = s3d.box("ChamferedExtrusion", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(part, CHAMFER_WIDTH)