import sand3d as s3d

OUTER_RADIUS = 45
KNOB_HEIGHT = 20
SLOT_WIDTH = 12
SLOT_DEPTH = 6
BOSS_RADIUS = 8
BOSS_HEIGHT = 6
CHAMFER_SIZE = 1.5

knob = s3d.revolve("Knob", [(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, KNOB_HEIGHT - CHAMFER_SIZE), (OUTER_RADIUS - CHAMFER_SIZE, KNOB_HEIGHT), (0, KNOB_HEIGHT)])
slot = s3d.at(s3d.box("SlotTool", SLOT_WIDTH, SLOT_DEPTH, KNOB_HEIGHT), x=OUTER_RADIUS - SLOT_DEPTH / 2, y=-SLOT_DEPTH / 2, z=0)
s3d.cut(knob, slot)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=KNOB_HEIGHT)
s3d.join(knob, boss)