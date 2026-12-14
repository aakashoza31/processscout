import sand3d as s3d

WIDTH = 70.0
DEPTH = 30.0
HEIGHT = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
POCKET_WIDTH = 40.0
POCKET_DEPTH = 20.0
POCKET_DEPTH_CUT = 3.0
HOLE_X = 20.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 2.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0

base = s3d.at(s3d.box("result", WIDTH, DEPTH, HEIGHT), z=RIB_HEIGHT)
rib = s3d.box("bottom reinforcing rib", RIB_WIDTH, DEPTH, RIB_HEIGHT)
s3d.join(base, rib)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_DEPTH_CUT, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_X).move(z=HEIGHT + RIB_HEIGHT), cbore=(CBORE_DIAMETER, CBORE_DEPTH))