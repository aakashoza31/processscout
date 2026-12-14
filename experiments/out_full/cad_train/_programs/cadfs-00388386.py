import sand3d as s3d

BASE_LENGTH = 96.0
BASE_DEPTH = 90.0
BASE_HEIGHT = 18.0
BASE_FILLET = 3.0
SUPPORT_LEFT = 12.0
SUPPORT_RIGHT = 84.0
SUPPORT_FRONT = 52.0
SUPPORT_BACK = 90.0
SUPPORT_TOP = 85.0
SUPPORT_FRONT_TOP = 35.0
SLOT_LEFT = 51.0
SLOT_RIGHT = 59.0
SLOT_FRONT = 67.0
SLOT_BACK = 91.0
SLOT_BOTTOM = 63.0
BOSS_X0 = 25.0
BOSS_X1 = 71.0
BOSS_CENTER_Y = 32.0
BOSS_OUTER_RADIUS = 13.0
BOSS_INNER_RADIUS = 6.0
BOSS_HEIGHT = 5.0
BOSS_CUT_DEPTH = 3.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_DEPTH, r=BASE_FILLET), BASE_HEIGHT)
s3d.fillet(base, BASE_FILLET, edges="all")
support_profile = s3d.poly([(0, 0), (SUPPORT_BACK - SUPPORT_FRONT, 0), (SUPPORT_BACK - SUPPORT_FRONT, SUPPORT_TOP - BASE_HEIGHT), (0, SUPPORT_FRONT_TOP - BASE_HEIGHT)])
support = s3d.extrude("support", support_profile, SUPPORT_RIGHT - SUPPORT_LEFT, on=s3d.Frame((SUPPORT_LEFT - BASE_LENGTH / 2, SUPPORT_FRONT - BASE_DEPTH / 2, BASE_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(base, support)
slot = s3d.extrude("slot", s3d.rect(SLOT_RIGHT - SLOT_LEFT, SLOT_BACK - SLOT_FRONT), SUPPORT_TOP - SLOT_BOTTOM + 20.0)
slot = s3d.at(slot, x=(SLOT_LEFT + SLOT_RIGHT) / 2 - BASE_LENGTH / 2, y=(SLOT_FRONT + SLOT_BACK) / 2 - BASE_DEPTH / 2, z=SLOT_BOTTOM)
s3d.cut(base, slot)
outer_profile = s3d.slot((BOSS_X1 - BOSS_X0) + 2 * BOSS_OUTER_RADIUS, 2 * BOSS_OUTER_RADIUS)
outer = s3d.extrude("boss", outer_profile, BOSS_HEIGHT)
outer = s3d.at(outer, x=(BOSS_X0 + BOSS_X1) / 2 - BASE_LENGTH / 2, y=BOSS_CENTER_Y - BASE_DEPTH / 2, z=BASE_HEIGHT)
s3d.join(base, outer)
inner_profile = s3d.slot((BOSS_X1 - BOSS_X0) + 2 * BOSS_INNER_RADIUS, 2 * BOSS_INNER_RADIUS)
inner = s3d.extrude("boss recess", inner_profile, BOSS_CUT_DEPTH + 1.0)
inner = s3d.at(inner, x=(BOSS_X0 + BOSS_X1) / 2 - BASE_LENGTH / 2, y=BOSS_CENTER_Y - BASE_DEPTH / 2, z=BASE_HEIGHT + BOSS_HEIGHT - BOSS_CUT_DEPTH)
s3d.cut(base, inner)
relief = s3d.box("underside relief", 20.0, 5.0, 4.0)
relief = s3d.at(relief, x=32.0 - BASE_LENGTH / 2, y=2.5 - BASE_DEPTH / 2)
s3d.cut(base, relief)