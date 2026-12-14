import sand3d as s3d

KNOB_WIDTH = 70
KNOB_HEIGHT = 20
KNOB_DEPTH = 8
SLOT_WIDTH = 5
SLOT_HEIGHT = 10
SLOT_DEPTH = 6
FILLET_RADIUS = 2
CHAMFER_DEPTH = 0.5
BOSS_DIAMETER = 10
BOSS_HEIGHT = 4

body = s3d.extrude("KnobBody", s3d.rect(KNOB_WIDTH, KNOB_HEIGHT, r=FILLET_RADIUS), KNOB_DEPTH)
s3d.chamfer(body, CHAMFER_DEPTH, edges="bottom")
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=KNOB_DEPTH)
s3d.join(body, boss)
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=body.face("top"))