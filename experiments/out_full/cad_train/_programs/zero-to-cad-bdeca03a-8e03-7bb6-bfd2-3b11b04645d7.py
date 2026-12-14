import sand3d as s3d

LENGTH = 100
WIDTH = 60
THICKNESS = 8
SLOT_LENGTH = 60
SLOT_WIDTH = 10
FILLET_RADIUS = 2
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 8
HOLE_OFFSET = 15
BOSS_HEIGHT = 5
BOSS_LENGTH = 40
BOSS_WIDTH = 30
POCKET_DEPTH = 3
POCKET_WIDTH = 25
POCKET_LENGTH = 30

base = s3d.extrude("Part", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), THICKNESS)
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + CHAMFER_DIST * 4)
slot_tool = s3d.at(slot_tool, y=-WIDTH / 4, z=-CHAMFER_DIST * 2)
base = s3d.cut(base, slot_tool)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
boss = s3d.at(s3d.box("Boss", BOSS_LENGTH, BOSS_WIDTH, BOSS_HEIGHT), z=THICKNESS)
base = s3d.join(base, boss)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("top").move(y=-WIDTH / 8))
s3d.chamfer(base, CHAMFER_DIST, edges="all", angle=30)