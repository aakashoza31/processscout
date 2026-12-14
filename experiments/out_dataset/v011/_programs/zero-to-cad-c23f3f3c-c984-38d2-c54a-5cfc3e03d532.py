import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
HEIGHT = 10.0
FILLET_RADIUS = 2.0
CHAMFER = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_DEPTH = 30.0
RIB_SPACING = 10.0
RIB_COUNT = 6
BOLT_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 3.0
OFFSET_X = 30.0
OFFSET_Y = 10.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 20.0
POCKET_HEIGHT = 4.0
POCKET_CIRCLE_DIA = 10.0

base = s3d.extrude("shoe", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_HEIGHT, on=base.face("top"))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=0)
s3d.join(base, ribs)
s3d.hole(base, BOLT_DIAMETER, on=s3d.grid(2, 2, 2 * OFFSET_X, 2 * OFFSET_Y), cbore=(CBORE_DIAMETER, CBORE_DEPTH))