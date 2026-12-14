import sand3d as s3d

HALF_WIDTH = 27.5
LEFT_HEIGHT = 6.0
RIGHT_HEIGHT = 1.0
DEPTH = 30.0
CHAMFER_WIDTH = 0.2
CHAMFER_OPPOSITE_WIDTH = 0.3

profile = s3d.poly([(-HALF_WIDTH, -RIGHT_HEIGHT / 2), (-HALF_WIDTH, LEFT_HEIGHT - RIGHT_HEIGHT / 2), (HALF_WIDTH, RIGHT_HEIGHT / 2), (HALF_WIDTH, -RIGHT_HEIGHT / 2)])
part = s3d.extrude("ChamferedExtrusion", profile, DEPTH)
part = s3d.chamfer(part, CHAMFER_WIDTH)
