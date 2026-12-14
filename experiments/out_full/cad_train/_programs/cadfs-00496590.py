import sand3d as s3d

HALF_LENGTH = 38.1
HALF_WIDTH = 25.4
BASE_HEIGHT = 12.7
HOLE_RADIUS = 12.7
RECESS_DEPTH = 2.54
LEFT_SLOT_START = -35.56
LEFT_SLOT_END = -29.21
CENTER_SLOT_START = -5.04
CENTER_SLOT_END = 5.12
FRONT_STEP_START = 11.88
FRONT_STEP_END = 30.45
FRONT_STEP_BOTTOM = 7.62
BOSS_RADIUS = 4.7625
BOSS_CENTER_Y = 6.24
BOSS_LENGTH = 6.35
X_SHIFT = (2 * HALF_LENGTH + BOSS_LENGTH) / 2 - HALF_LENGTH

base = s3d.extrude("MainSolid", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH), BASE_HEIGHT)
s3d.at(base, x=-X_SHIFT)
s3d.hole(base, 2 * HOLE_RADIUS)
s3d.pocket(base, s3d.rect(LEFT_SLOT_END - LEFT_SLOT_START, 2 * HALF_WIDTH + 4), depth=RECESS_DEPTH, on=base.face("top").move(x=(LEFT_SLOT_START + LEFT_SLOT_END) / 2 - X_SHIFT))
s3d.pocket(base, s3d.rect(CENTER_SLOT_END - CENTER_SLOT_START, 2 * HALF_WIDTH + 4), depth=RECESS_DEPTH, on=base.face("top").move(x=(CENTER_SLOT_START + CENTER_SLOT_END) / 2 - X_SHIFT))

step_profile = s3d.poly([
    (FRONT_STEP_START - X_SHIFT, FRONT_STEP_BOTTOM),
    (FRONT_STEP_END - X_SHIFT, FRONT_STEP_BOTTOM),
    (FRONT_STEP_END - 2.93 - X_SHIFT, BASE_HEIGHT),
    (FRONT_STEP_START + 2.93 - X_SHIFT, BASE_HEIGHT),
])
step_tool = s3d.extrude("StepCut", step_profile, 2 * HALF_WIDTH + 2, both=True)
s3d.transform(step_tool, rx=90)
s3d.cut(base, step_tool)

boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_LENGTH), x=HALF_LENGTH - X_SHIFT, y=BOSS_CENTER_Y, z=BASE_HEIGHT / 2, ry=90)
s3d.join(base, boss)