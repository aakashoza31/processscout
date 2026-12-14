import sand3d as s3d

BAR_LENGTH = 80.0
BAR_WIDTH = 20.0
BAR_THICKNESS = 5.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 3.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
THREAD_DIAMETER = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0
MARGIN = 5.0

slot_length = BAR_LENGTH - 2 * MARGIN
boss_x = BAR_LENGTH / 2 - BOSS_DIAMETER / 2
jaw = s3d.box("Jaw", BAR_LENGTH, BAR_WIDTH, BAR_THICKNESS)
slot = s3d.at(s3d.box("slot tool", slot_length, SLOT_WIDTH, SLOT_DEPTH + BAR_THICKNESS), z=BAR_THICKNESS - SLOT_DEPTH / 2 - (SLOT_DEPTH + BAR_THICKNESS) / 2)
s3d.cut(jaw, slot)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_x)
s3d.join(jaw, boss)
s3d.hole(jaw, THREAD_DIAMETER, on=(boss_x, 0))
s3d.chamfer(jaw, CHAMFER_DISTANCE, edges="top")
s3d.fillet(jaw, FILLET_RADIUS, edges="top")