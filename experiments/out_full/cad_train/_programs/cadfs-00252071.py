import sand3d as s3d

SIDE_LENGTH = 10.0
EXTRUSION_DEPTH = 10.0
CHAMFER_WIDTH = 1.0

part = s3d.box("ChamferedBlock", SIDE_LENGTH, SIDE_LENGTH, EXTRUSION_DEPTH)
s3d.chamfer(part, CHAMFER_WIDTH)