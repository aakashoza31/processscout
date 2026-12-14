import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 40.0
MID_WIDTH = 50.0
MID_DEPTH = 30.0
TOP_WIDTH = 40.0
TOP_DEPTH = 30.0
HEIGHT = 30.0
MID_HEIGHT = 15.0
ARC_CUT_DIAMETER = 20.0
CENTRAL_HOLE_DIAMETER = 12.0
EDGE_CHAMFER = 0.8
SIDE_HOLE_DIAMETER = 4.0
SIDE_HOLE_SPACING = 30.0
SIDE_HOLE_OFFSET = 5.0

body = s3d.loft("Lofted body",
    s3d.at(s3d.rect(BASE_WIDTH, BASE_DEPTH)),
    s3d.at(s3d.rect(MID_WIDTH, MID_DEPTH), z=MID_HEIGHT),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_DEPTH), z=HEIGHT))
s3d.chamfer(body, EDGE_CHAMFER)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
s3d.hole(body, SIDE_HOLE_DIAMETER, on=[
    s3d.Frame((0, -SIDE_HOLE_SPACING / 2, MID_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, SIDE_HOLE_SPACING / 2, MID_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1))])