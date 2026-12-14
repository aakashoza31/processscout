import sand3d as s3d

KNOB_BASE_RADIUS = 30.0
KNOB_BASE_HEIGHT = 20.0
KNOB_STEP_RADIUS = 22.0
KNOB_STEP_HEIGHT = 8.0
HEX_BOSS_RADIUS = 10.0
HEX_BOSS_HEIGHT = 12.0
SET_SCREW_DIAMETER = 4.0
CHAMFER_DISTANCE = 0.8
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 4.0
FILLET_RADIUS = 0.5

base = s3d.extrude("knob", s3d.circle(2 * KNOB_BASE_RADIUS), KNOB_STEP_HEIGHT)
step = s3d.at(s3d.extrude("step", s3d.circle(2 * KNOB_STEP_RADIUS), KNOB_BASE_HEIGHT - KNOB_STEP_HEIGHT), z=KNOB_STEP_HEIGHT)
boss = s3d.at(s3d.extrude("hex boss", s3d.polygon(6, HEX_BOSS_RADIUS), HEX_BOSS_HEIGHT), z=KNOB_BASE_HEIGHT, rz=30)
s3d.join(base, step, boss)
s3d.hole(base, SET_SCREW_DIAMETER, depth=KNOB_BASE_HEIGHT + HEX_BOSS_HEIGHT)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH), x=SLOT_DEPTH / 2, y=-KNOB_BASE_RADIUS + SLOT_LENGTH / 2, z=KNOB_BASE_HEIGHT / 2 + SLOT_WIDTH / 2 - SLOT_DEPTH / 2)
s3d.cut(base, slot)
s3d.chamfer(base, min(CHAMFER_DISTANCE, FILLET_RADIUS), angle=30)