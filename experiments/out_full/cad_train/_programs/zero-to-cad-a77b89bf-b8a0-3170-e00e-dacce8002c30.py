import sand3d as s3d

TOTAL_WIDTH = 80
JAW_HEIGHT = 20
THICKNESS = 15
LOBE_RADIUS = 15
LOBE_OFFSET = TOTAL_WIDTH / 2 + LOBE_RADIUS / 2
GROOVE_WIDTH = 10
GROOVE_DEPTH = 6
HOLE_DIAMETER = 5
HOLE_OFFSET = 30
RIB_WIDTH = 6
RIB_HEIGHT = 8
RIB_SPACING = 12
CHAMFER_SIZE = 1

base = s3d.extrude("base", s3d.rect(TOTAL_WIDTH, JAW_HEIGHT), THICKNESS)
lobes = s3d.at(s3d.cylinder("lobe", LOBE_RADIUS * 2, THICKNESS), on=[s3d.Frame((-LOBE_OFFSET, 0, 0)), s3d.Frame((LOBE_OFFSET, 0, 0))])
s3d.join(base, lobes)
s3d.pocket(base, s3d.rect(GROOVE_WIDTH, JAW_HEIGHT), depth=GROOVE_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), THICKNESS), on=[s3d.Frame((-28, 0, 0)), s3d.Frame((-16, 0, 0)), s3d.Frame((-4, 0, 0)), s3d.Frame((8, 0, 0)), s3d.Frame((20, 0, 0))])
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_SIZE, edges=["base.side", "rib.side"])