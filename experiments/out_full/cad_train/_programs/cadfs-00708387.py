import sand3d as s3d

RADIUS = 7
EXTRUSION_DEPTH = 17
EXTRUSION_OFFSET = 25
CHAMFER_WIDTH = 1

part = s3d.extrude("ChamferedExtrusion", s3d.circle(2 * RADIUS), EXTRUSION_DEPTH)
s3d.chamfer(part, CHAMFER_WIDTH, edges="top")
