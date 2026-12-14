import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
THICKNESS = 8.0
BEVEL_CHAMFER = 2.0
SLOT_LENGTH = 45.0
SLOT_WIDTH = 6.0
SLOT_OFFSET_Y = 0.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
BOSS_OFFSET_X = -30.0
BOSS_OFFSET_Y = 0.0
EDGE_FILLET = 0.5

plate = s3d.extrude("Plate", s3d.rect(WIDTH, DEPTH), THICKNESS)
s3d.chamfer(plate, BEVEL_CHAMFER)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS + 2 * BEVEL_CHAMFER, on=plate.face("top"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=BOSS_OFFSET_X, y=BOSS_OFFSET_Y, z=THICKNESS)
s3d.fillet(boss, EDGE_FILLET, edges="all")
s3d.join(plate, boss)