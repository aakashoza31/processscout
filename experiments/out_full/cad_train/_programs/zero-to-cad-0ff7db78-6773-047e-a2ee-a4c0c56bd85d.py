import sand3d as s3d

OUTER_DIAMETER = 70.0
THICKNESS = 12.0
INNER_HEX_DIAMETER = 45.0
BLIND_HOLE_DIAMETER = 8.0
BLIND_HOLE_DEPTH = 8.0
CORNER_CHAMFER = 2.0
EDGE_FILLET = 1.5
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 20.0

part = s3d.extrude("Part", s3d.polygon(6, OUTER_DIAMETER), THICKNESS)
s3d.transform(part, rz=90)
s3d.chamfer(part, CORNER_CHAMFER, edges="top")
s3d.fillet(part, EDGE_FILLET, edges="side")
s3d.hole(part, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=part.face("top"))
s3d.pocket(part, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=part.face("bottom").move(y=SLOT_OFFSET))
s3d.pocket(part, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=part.face("bottom").move(y=-SLOT_OFFSET))
s3d.cut(part, s3d.at(s3d.extrude("hex cavity", s3d.polygon(6, INNER_HEX_DIAMETER), THICKNESS), z=0))