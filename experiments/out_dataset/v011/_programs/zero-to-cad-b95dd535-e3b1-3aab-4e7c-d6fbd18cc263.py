import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 12.0
CORNER_RADIUS = 6.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 8.0
M8_CLEARANCE_DIA = 9.0
HOLE_OFFSET = 20.0
EDGE_FILLET_RADIUS = 1.5
TOP_CHAMFER = 0.6
RIB_THICKNESS = 4.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0

base = s3d.extrude("mounting block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=CORNER_RADIUS), BLOCK_THICKNESS)
s3d.pocket(base, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=base.face("top"))
s3d.hole(base, M8_CLEARANCE_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
rib_length = BLOCK_LENGTH - 2 * CORNER_RADIUS
rib = s3d.at(s3d.box("rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), z=BLOCK_THICKNESS - RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(1, 3, 0, RIB_SPACING).move(y=RIB_SPACING / 4))
s3d.join(base, ribs)
s3d.chamfer(base, TOP_CHAMFER, edges="top")