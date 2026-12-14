import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
THICKNESS = 10.0
SPLIT_ANGLE = 30.0
RADIUSED_EDGE = 2.0
CHAMFER = 0.5
MOUNTING_HOLE_COUNT = 4
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_OFFSET = 25.0
ring = s3d.extrude("Ring", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(ring, INNER_DIAMETER, depth=THICKNESS)
splitter = s3d.at(s3d.box("split cutter", THICKNESS, OUTER_DIAMETER, THICKNESS), x=OUTER_DIAMETER / 2, z=0, rz=SPLIT_ANGLE / 2)
s3d.cut(ring, splitter)
s3d.fillet(ring, RADIUSED_EDGE, edges="bottom")
s3d.chamfer(ring, CHAMFER, edges="top")