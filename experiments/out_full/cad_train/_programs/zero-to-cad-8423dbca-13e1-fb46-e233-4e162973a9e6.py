import sand3d as s3d

OUTER_DIAMETER = 80.0
COLLAR_THICKNESS = 10.0
BORE_DIAMETER = 22.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 6.0
SLOT_END_RADIUS = 1.27
SLOT_COUNT = 4
CHAMFER_DISTANCE = 0.5
BOSS_EXTRA_RADIUS = 5.0

collar = s3d.extrude("Collar", s3d.circle(OUTER_DIAMETER), COLLAR_THICKNESS)
s3d.hole(collar, BORE_DIAMETER)
boss = s3d.at(s3d.extrude("Boss", s3d.circle(BORE_DIAMETER + 2 * BOSS_EXTRA_RADIUS), COLLAR_THICKNESS / 2), z=COLLAR_THICKNESS / 2)
s3d.join(collar, boss)
slot = s3d.extrude("Slot", s3d.rect(SLOT_WIDTH, SLOT_DEPTH, r=SLOT_END_RADIUS), COLLAR_THICKNESS + 2)
slots = s3d.at(slot, on=s3d.ring(SLOT_COUNT, OUTER_DIAMETER / 2 - SLOT_DEPTH / 2), z=-1)
s3d.cut(collar, slots)
s3d.chamfer(collar, CHAMFER_DISTANCE, edges="all", angle=45)
