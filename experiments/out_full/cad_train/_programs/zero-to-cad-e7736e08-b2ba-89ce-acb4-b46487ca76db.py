import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 10.0
CROSS_WIDTH = 48.0
CROSS_THICKNESS = 4.0
GROOVE_DIAMETER = 70.0
GROOVE_DEPTH = 4.0
LIP_HEIGHT = 4.0
LIP_THICKNESS = 2.0
LIP_BASE_FILLET = 0.5
LIP_OVERLAP = 0.3
EDGE_CHAMFER = 0.5
base = s3d.tube("base", OUTER_DIAMETER, INNER_DIAMETER, THICKNESS)
vertical = s3d.at(s3d.box("vertical cross", CROSS_THICKNESS, CROSS_WIDTH, THICKNESS), z=0)
horizontal = s3d.at(s3d.box("horizontal cross", CROSS_WIDTH, CROSS_THICKNESS, THICKNESS), z=0)
s3d.join(base, vertical, horizontal)
s3d.pocket(base, s3d.circle(GROOVE_DIAMETER), depth=GROOVE_DEPTH, on=base.face("bottom"))
lip = s3d.box("sealing lip", LIP_HEIGHT, LIP_THICKNESS, LIP_THICKNESS)
s3d.fillet(lip, LIP_BASE_FILLET)
lip_start = OUTER_DIAMETER / 2 - LIP_OVERLAP
lips = s3d.at(lip, on=s3d.ring(4, lip_start).move(z=THICKNESS / 2 - LIP_THICKNESS / 2))
s3d.join(base, lips)
s3d.chamfer(base, EDGE_CHAMFER, angle=30, edges="top")