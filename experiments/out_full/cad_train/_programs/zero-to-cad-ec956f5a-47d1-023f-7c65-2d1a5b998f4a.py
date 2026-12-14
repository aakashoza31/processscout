import sand3d as s3d

TOTAL_WIDTH = 80.0
TOTAL_HEIGHT = 30.0
THICKNESS = 6.0
CENTRAL_WIDTH = 60.0
TAB_WIDTH = 10.0
CUTOUT_WIDTH = 40.0
CUTOUT_HEIGHT = 15.0
EDGE_FILLET = 2.0
CHAMFER = 0.5
HOLE_DIAMETER = 3.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 8.0

strap = s3d.extrude("Strap", s3d.rect(TOTAL_WIDTH, TOTAL_HEIGHT), THICKNESS)
strap = s3d.fillet(strap, EDGE_FILLET, edges="top")
strap = s3d.cut(strap, s3d.at(s3d.box("cutout", CUTOUT_WIDTH, CUTOUT_HEIGHT, THICKNESS + 2 * EDGE_FILLET), z=-EDGE_FILLET))
s3d.hole(strap, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
strap = s3d.chamfer(strap, CHAMFER, edges="bottom")