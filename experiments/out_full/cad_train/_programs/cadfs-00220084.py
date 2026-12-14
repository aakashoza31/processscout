import sand3d as s3d

HALF_WIDTH = 12.7
HALF_HEIGHT = 69.85
EXTRUSION_DEPTH = 1524
CHAMFER_WIDTH = 50.8

shape = s3d.extrude("ChamferedExtrusion", s3d.poly([(-HALF_HEIGHT, 0), (HALF_HEIGHT - CHAMFER_WIDTH, 0), (HALF_HEIGHT, CHAMFER_WIDTH), (HALF_HEIGHT, EXTRUSION_DEPTH), (-HALF_HEIGHT, EXTRUSION_DEPTH)]), 2 * HALF_WIDTH, both=True, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))