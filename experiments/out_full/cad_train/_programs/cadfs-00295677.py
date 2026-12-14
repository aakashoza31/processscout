import sand3d as s3d

OUTER_RADIUS = 20.78
HOLE_RADIUS = 13.0
DEPTH = 10.0
CHAMFER_WIDTH = 1.0
CORNER_FILLET_RADIUS = 2.0

body = s3d.extrude("Hexagonal ring", s3d.polygon(6, 2 * OUTER_RADIUS), DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top bottom")
s3d.fillet(body, CORNER_FILLET_RADIUS, edges="side")