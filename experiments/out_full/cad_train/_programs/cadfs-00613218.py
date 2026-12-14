import sand3d as s3d

OUTER_RADIUS = 7.0
INNER_RADIUS = 3.0
THICKNESS = 3.15
CHAMFER_WIDTH = 0.8

washer = s3d.tube("ChamferedWasher", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, THICKNESS)
s3d.chamfer(washer, CHAMFER_WIDTH)