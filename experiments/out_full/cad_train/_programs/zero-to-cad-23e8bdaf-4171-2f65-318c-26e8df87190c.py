import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 15.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 5.0
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 40.0
HOLE_OFFSET = 15.0
HOLE_COUNT = 2
RIB_WIDTH = 5.0
RIB_HEIGHT = 5.0
RIB_DEPTH = 3.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 5.0
POCKET_DEPTH = 4.0
RIB_SPACING = 20.0

rail = s3d.box("Rail", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
s3d.chamfer(rail, CHAMFER_DIST, edges="side")
s3d.pocket(rail, s3d.rect(GROOVE_WIDTH, GROOVE_DEPTH), depth=GROOVE_DEPTH, on=rail.face("top").move(y=RAIL_HEIGHT / 2 - GROOVE_DEPTH / 2))
s3d.hole(rail, HOLE_DIAMETER, on=s3d.Frame(origin=(0, -RAIL_HEIGHT / 2, 65), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.pocket(rail, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=s3d.grid(5, 1, RIB_SPACING).move(x=5, z=RAIL_LENGTH))
s3d.pocket(rail, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=rail.face("bottom"))