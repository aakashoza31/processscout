import sand3d as s3d

WIDTH = 44.45
DEPTH = 50.8
HEIGHT = 12.7
CHAMFER_WIDTH = 5.08
HOLE_DIAMETER = 1.27
HOLE_X_OFFSET = 6.42
HOLE_Z = 6.35

part = s3d.box("ChamferedPart", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(part, CHAMFER_WIDTH, edges="all")
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((HOLE_X_OFFSET, 0, HOLE_Z), normal=(0, 1, 0)), depth=DEPTH + 2 * CHAMFER_WIDTH)