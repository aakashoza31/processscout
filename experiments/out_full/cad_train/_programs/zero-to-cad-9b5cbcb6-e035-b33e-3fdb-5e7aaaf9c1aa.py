import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 10.0
WALL_THICKNESS = 5.0
SPLIT_WIDTH = 4.0
SPLIT_DEPTH = 5.0
THREAD_DIAMETER = 4.0
THREAD_DEPTH = 6.0
CHAMFER = 0.8
CBORE_DIAMETER = 6.0
CBORE_DEPTH = 3.0

part = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
groove = s3d.at(s3d.extrude("groove", s3d.rect(SPLIT_WIDTH, THICKNESS), SPLIT_DEPTH), z=THICKNESS - SPLIT_DEPTH)
s3d.cut(part, groove)
s3d.hole(part, THREAD_DIAMETER, depth=THREAD_DEPTH)
s3d.hole(part, CBORE_DIAMETER, depth=THICKNESS, on=[(-30.0, 0), (30.0, 0)])
s3d.chamfer(part, CHAMFER, angle=30)