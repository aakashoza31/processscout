import sand3d as s3d

LENGTH = 2.0 * 148.28
WIDTH = 2.0 * 54.98
EXTRUSION_DEPTH = 25.0
CHAMFER_WIDTH = 5.0
CHAMFER_ANGLE = 45.0

block = s3d.extrude("ChamferedBlock", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, 2 * EXTRUSION_DEPTH), (-WIDTH / 2 + CHAMFER_WIDTH, 2 * EXTRUSION_DEPTH), (-WIDTH / 2, 2 * EXTRUSION_DEPTH - CHAMFER_WIDTH)]), LENGTH)
s3d.at(block, x=LENGTH / 2, z=0, rx=90, rz=90)
