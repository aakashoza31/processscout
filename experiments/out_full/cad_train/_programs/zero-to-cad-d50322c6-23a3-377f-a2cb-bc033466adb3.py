import sand3d as s3d

BLOCK_LENGTH = 70.0
BLOCK_WIDTH = 50.0
BLOCK_THICKNESS = 12.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 45.0
SLOT_OFFSET = 5.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.75
CORNER_HOLE_DIAMETER = 6.0
CORNER_HOLE_PADDING = 10.0
CBORE_RADIUS = 2.5
CBORE_OUTER_RADIUS = 4.0
CBORE_DEPTH = 2.0
CUTTER_EXTRA_DEPTH = 2.0

plate = s3d.extrude("Part", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_THICKNESS)
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BLOCK_THICKNESS + CUTTER_EXTRA_DEPTH)
slot_front = s3d.at(s3d.copy(slot_tool), x=0, y=BLOCK_WIDTH / 2, z=BLOCK_THICKNESS / 2, rx=90)
slot_back = s3d.at(slot_tool, x=0, y=-BLOCK_WIDTH / 2, z=BLOCK_THICKNESS / 2, rx=-90)
s3d.cut(plate, slot_front, slot_back)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BLOCK_THICKNESS)
s3d.join(plate, boss)
hole_frames = s3d.grid(2, 2, BLOCK_LENGTH - CORNER_HOLE_PADDING, BLOCK_WIDTH - CORNER_HOLE_PADDING)
s3d.hole(plate, CORNER_HOLE_DIAMETER, on=hole_frames, cbore=(2 * CBORE_OUTER_RADIUS, CBORE_DEPTH))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")