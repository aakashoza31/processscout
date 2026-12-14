import sand3d as s3d

RADIUS = 2.95
DEPTH = 10.0
CHAMFER_WIDTH = 0.2
SEGMENT_COUNT = 48

body = s3d.extrude("ChamferedCylinder", s3d.polygon(SEGMENT_COUNT, 2 * RADIUS), DEPTH)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top bottom")