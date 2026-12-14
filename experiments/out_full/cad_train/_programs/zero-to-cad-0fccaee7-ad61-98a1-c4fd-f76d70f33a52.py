import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 20.0
SHAFT_BORE_DIAMETER = 8.0
LEVER_WIDTH = 6.0
LEVER_DEPTH = 12.0
LEVER_HEIGHT = 10.0
BOSS_RADIUS = 4.0
BOSS_HEIGHT = 3.0
FILLET_RADIUS = 0.5

knob = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT)
s3d.hole(knob, SHAFT_BORE_DIAMETER)
slot = s3d.at(s3d.box("Lever slot cutter", LEVER_WIDTH, LEVER_DEPTH, LEVER_HEIGHT), z=KNOB_HEIGHT - LEVER_HEIGHT)
s3d.cut(knob, slot)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.join(knob, boss)
s3d.fillet(knob, FILLET_RADIUS, edges="top")