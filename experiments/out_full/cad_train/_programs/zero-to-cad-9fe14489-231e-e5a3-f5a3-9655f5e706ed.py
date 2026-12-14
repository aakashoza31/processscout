import sand3d as s3d
SPACER_WIDTH = 60.0
SPACER_DEPTH = 30.0
SPACER_THICKNESS = 8.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
CHAMFER = 1.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0

base = s3d.box("Spacer", SPACER_WIDTH, SPACER_DEPTH, SPACER_THICKNESS)
slot = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SPACER_THICKNESS), z=SPACER_THICKNESS/2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER, edges="side")
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS*2, BOSS_HEIGHT), z=SPACER_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, SPACER_WIDTH/2))