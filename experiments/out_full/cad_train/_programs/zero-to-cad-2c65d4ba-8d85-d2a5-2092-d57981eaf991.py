import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_THICKNESS = 15.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
POCKET_WIDTH = 12.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 5.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 60.0
SLOT_OFFSET_Y = 18.0
CORNER_HOLE_DIAMETER = 6.0
CORNER_HOLE_OFFSET = 12.0
CBORE_RADIUS = 2.5
CBORE_OUTER_RADIUS = 5.0
CBORE_DEPTH = 2.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.7
RIB_HEIGHT = 4.0
RIB_WIDTH = 30.0
RIB_LENGTH = 10.0

base = s3d.extrude("MountingBlock", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_THICKNESS)
rib = s3d.at(s3d.box("UndersideRib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib)
boss = s3d.at(s3d.cylinder("CentralBoss", BOSS_DIAMETER, BOSS_HEIGHT), z=BLOCK_THICKNESS)
s3d.join(base, boss)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=base.face("top"))
slot_tool = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BLOCK_THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_DISTANCE)
slot_tool = s3d.at(slot_tool, z=-CHAMFER_DISTANCE, on=[s3d.Frame((0, -SLOT_OFFSET_Y, 0)), s3d.Frame((0, SLOT_OFFSET_Y, 0))])
s3d.cut(base, slot_tool)
hole_frames = s3d.grid(2, 2, BLOCK_LENGTH - 2 * CORNER_HOLE_OFFSET, BLOCK_WIDTH - 2 * CORNER_HOLE_OFFSET)
s3d.hole(base, CORNER_HOLE_DIAMETER, cbore=(CBORE_OUTER_RADIUS, CBORE_DEPTH), on=hole_frames)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
s3d.at(base, z=RIB_HEIGHT)