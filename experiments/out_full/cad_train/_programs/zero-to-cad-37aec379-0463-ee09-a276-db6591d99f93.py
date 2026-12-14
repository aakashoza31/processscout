import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
BEARING_SEAT_RADIUS = 10.0
BEARING_SEAT_DEPTH = 8.0
TAB_LENGTH = 15.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 5.0
RIB_WIDTH = 5.0
RIB_MARGIN = 5.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 10.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 12.0
HOLE_SPACING = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8

base = s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
s3d.fillet(base, FILLET_RADIUS, edges="top")
boss = s3d.at(s3d.box("SideBoss", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), x=-BLOCK_LENGTH / 2 - TAB_LENGTH / 2, y=0, z=TAB_HEIGHT / 2)
s3d.join(base, boss)
s3d.hole(base, BEARING_SEAT_RADIUS * 2, depth=BEARING_SEAT_DEPTH, on=base.face("top"))
rib_length = BLOCK_WIDTH - 2 * RIB_MARGIN
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), y=RIB_OFFSET, z=BLOCK_HEIGHT)
s3d.join(base, ribs)
second_rib = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), y=-RIB_OFFSET, z=BLOCK_HEIGHT + RIB_HEIGHT)
s3d.join(base, second_rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING).move(y=0, z=BLOCK_HEIGHT + 2 * RIB_HEIGHT))