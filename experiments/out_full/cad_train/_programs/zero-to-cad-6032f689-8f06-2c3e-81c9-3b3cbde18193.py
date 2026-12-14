import sand3d as s3d

BLOCK_WIDTH = 80.0
BLOCK_HEIGHT = 60.0
BLOCK_THICKNESS = 20.0
CORNER_RADIUS = 5.0
HEX_FLAT_TO_FLAT = 30.0
HEX_POCKET_DEPTH = 12.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 10.0
CHAMFER_SIZE = 1.0

base = s3d.extrude("Base", s3d.rect(BLOCK_WIDTH, BLOCK_HEIGHT, r=CORNER_RADIUS), BLOCK_THICKNESS)
rib_length = BLOCK_HEIGHT - 2 * CORNER_RADIUS
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=-(BLOCK_WIDTH / 2 - RIB_WIDTH / 2 - CORNER_RADIUS), z=-RIB_HEIGHT)
rib_other = s3d.at(s3d.copy(ribs), x=BLOCK_WIDTH / 2 - RIB_WIDTH / 2 - CORNER_RADIUS)
s3d.join(base, ribs, rib_other)
s3d.pocket(base, s3d.polygon(6, HEX_FLAT_TO_FLAT / 0.866), depth=HEX_POCKET_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, HOLE_OFFSET_Y), (HOLE_SPACING / 2, HOLE_OFFSET_Y), (0, -HOLE_OFFSET_Y)])