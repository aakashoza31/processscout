import sand3d as s3d

WIDTH = 80.0
DEPTH = 40.0
THICKNESS = 10.0
POCKET_WIDTH = 60.0
POCKET_DEPTH = 30.0
POCKET_HEIGHT = 6.0
CORNER_FILLET = 3.0
EDGE_CHAMFER = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0

part = s3d.extrude("Parametric part", s3d.rect(WIDTH, DEPTH, r=CORNER_FILLET), THICKNESS)
s3d.chamfer(part, EDGE_CHAMFER, edges="top", angle=85)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_DEPTH, r=CORNER_FILLET), depth=THICKNESS, on=part.face("bottom"))