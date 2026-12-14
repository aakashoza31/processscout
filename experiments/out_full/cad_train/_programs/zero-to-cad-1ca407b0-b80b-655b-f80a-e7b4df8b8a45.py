import sand3d as s3d
KNOB_RADIUS = 30.0
KNOB_HEIGHT = 12.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 6.0
SHAFT_RADIUS = 6.0
SHAFT_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 4
HOLE_RADIUS_OFFSET = 20.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 14.0
SLOT_DEPTH = 3.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
GRIP_WIDTH = 8.0
GRIP_THICKNESS = 4.0
base = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
grip = s3d.at(s3d.extrude("Side grip", s3d.rect(GRIP_WIDTH, KNOB_HEIGHT, r=FILLET_RADIUS), GRIP_THICKNESS), x=KNOB_RADIUS, z=KNOB_HEIGHT / 2)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=KNOB_HEIGHT)
boss_straight_height = BOSS_HEIGHT - CHAMFER_DISTANCE
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, boss_straight_height), z=KNOB_HEIGHT + SHAFT_HEIGHT)
boss_top = s3d.at(s3d.cone("Boss top chamfer", BOSS_RADIUS * 2, CHAMFER_DISTANCE, d2=(BOSS_RADIUS - CHAMFER_DISTANCE) * 2), z=KNOB_HEIGHT + SHAFT_HEIGHT + boss_straight_height)
s3d.join(base, grip, shaft, boss, boss_top)
s3d.hole(base, HOLE_DIAMETER, depth=KNOB_HEIGHT + SHAFT_HEIGHT + BOSS_HEIGHT, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS_OFFSET))
slot = s3d.at(s3d.box("Side slot", SLOT_DEPTH, SLOT_LENGTH, SLOT_WIDTH), x=KNOB_RADIUS + GRIP_WIDTH / 2 - SLOT_DEPTH / 2, y=0, z=KNOB_HEIGHT / 2 + GRIP_THICKNESS / 2 - SLOT_WIDTH / 2)
s3d.cut(base, slot)