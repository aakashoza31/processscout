import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
FLANGE_THICKNESS = 12.0
BOSS_RADIUS = 22.0
BOSS_HEIGHT = 18.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 15.0
SLOT_RADIUS = 30.0
NUM_SLOTS = 12
CHAMFER_SIZE = 2.0

flange = s3d.extrude("flange", s3d.circle(2 * OUTER_RADIUS), FLANGE_THICKNESS)
s3d.hole(flange, 2 * INNER_RADIUS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=FLANGE_THICKNESS / 2)
s3d.join(flange, boss)
slot_tool = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, FLANGE_THICKNESS + CHAMFER_SIZE), z=FLANGE_THICKNESS / 2)
s3d.cut(flange, s3d.at(slot_tool, on=s3d.ring(NUM_SLOTS, SLOT_RADIUS)))
s3d.chamfer(flange, CHAMFER_SIZE, edges="top")