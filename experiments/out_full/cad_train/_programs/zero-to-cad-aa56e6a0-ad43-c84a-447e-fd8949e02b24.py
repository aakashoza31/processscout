import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 30.0
WALL_THICKNESS = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 12.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 40.0
HOLE_OFFSET = 10.0
RIB_SPACING = 15.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 20.0
RIB_DEPTH = 4.0

bracket = s3d.at(s3d.box("Bracket", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), y=2)
cavity = s3d.at(s3d.box("Cavity", BLOCK_LENGTH - 2 * WALL_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, BLOCK_HEIGHT - 2 * WALL_THICKNESS), y=2, z=WALL_THICKNESS)
s3d.cut(bracket, cavity)
s3d.hole(bracket, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, HOLE_OFFSET + 2), (HOLE_SPACING / 2, HOLE_OFFSET + 2)])
rib_count = int((BLOCK_LENGTH - 2 * WALL_THICKNESS) // RIB_SPACING)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(y=-BLOCK_WIDTH / 2 - RIB_DEPTH / 2 + 2), z=(BLOCK_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(bracket, ribs)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), WALL_THICKNESS * 3)
slot = s3d.at(slot, x=BLOCK_LENGTH / 2 - WALL_THICKNESS * 3, y=2, z=BLOCK_HEIGHT / 2 - BLOCK_HEIGHT / 4, ry=90)
s3d.cut(bracket, slot)