import sand3d as s3d

RADIUS = 48.04
DEPTH = 57.912
CHAMFER_WIDTH = 5.08
SEGMENT_COUNT = 128

body = s3d.extrude("ChamferedCylinder", s3d.circle(2 * RADIUS), DEPTH, taper=0)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top")