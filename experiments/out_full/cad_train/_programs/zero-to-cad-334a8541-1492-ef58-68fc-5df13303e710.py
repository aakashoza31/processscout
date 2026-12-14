import sand3d as s3d

WIDTH = 80.0
DEPTH = 80.0
SPACER_THICKNESS = 10.0
RIB_WIDTH = 30.0
RIB_DEPTH = 30.0
RIB_HEIGHT = 8.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 25.0
CHAMFER_SIZE = 1.0

base = s3d.box("spacer", WIDTH, DEPTH, SPACER_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=SPACER_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_OFFSET, HOLE_OFFSET))
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")