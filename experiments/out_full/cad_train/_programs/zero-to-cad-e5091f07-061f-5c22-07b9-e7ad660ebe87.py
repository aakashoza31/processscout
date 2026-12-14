import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 40.0
THICKNESS = 15.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 8.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 3.0
CHAMFER_SIZE = 1.0
HOLE_DIA = 5.0
HOLE_COUNT = 4
HOLE_RADIUS_OFFSET = 10.0

part = s3d.extrude("Part", s3d.circle(OUTER_DIA), THICKNESS)
s3d.hole(part, INNER_DIA)
groove_tool = s3d.at(s3d.tube("Groove cutter", OUTER_DIA, OUTER_DIA - GROOVE_WIDTH * 2, GROOVE_DEPTH), z=THICKNESS - GROOVE_DEPTH)
s3d.cut(part, groove_tool)
s3d.hole(part, HOLE_DIA, on=s3d.ring(HOLE_COUNT, OUTER_DIA / 2 - HOLE_RADIUS_OFFSET))
s3d.chamfer(part, CHAMFER_SIZE, angle=1)