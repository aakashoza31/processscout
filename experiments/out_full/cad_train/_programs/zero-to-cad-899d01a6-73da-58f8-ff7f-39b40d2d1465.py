import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
HEIGHT = 8.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 4.0
HOLE_MARGIN = 10.0
HOLE_DIAMETER = 6.0
CBORE_DIAMETER = 10.5
CBORE_DEPTH = 3.0
CHAMFER = 1.0

base = s3d.box("base", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(base, CHAMFER, angle=45)
s3d.hole(base, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=(HOLE_MARGIN, HOLE_MARGIN))
rib = s3d.at(s3d.box("rib", WIDTH, RIB_WIDTH, RIB_HEIGHT), z=HEIGHT)
s3d.join(base, rib)