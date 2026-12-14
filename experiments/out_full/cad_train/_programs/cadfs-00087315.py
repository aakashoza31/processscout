import sand3d as s3d

OUTER_HALF_X = 101.6
OUTER_HALF_Y = 114.47
INNER_HALF_X = 87.87
INNER_HALF_Y = 101.24
BODY_HEIGHT = 152.4
BOTTOM_THICKNESS = 25.4
BOSS_RADIUS = 74.03
BORE_RADIUS = 62.58
BOSS_HEIGHT = 101.6
FRONT_SLOT_X0 = -62.39
FRONT_SLOT_X1 = 67.89
FRONT_SLOT_Z0 = 114.62
FRONT_SLOT_Z1 = 132.6
SIDE_SLOT_Y0 = -79.89
SIDE_SLOT_Y1 = 74.02
SIDE_SLOT_Z0 = 122.57
SIDE_SLOT_Z1 = 140.53

part = s3d.box("part", 2 * OUTER_HALF_X, 2 * OUTER_HALF_Y, BODY_HEIGHT)
cavity = s3d.at(s3d.box("cavity", 2 * INNER_HALF_X, 2 * INNER_HALF_Y, BODY_HEIGHT - BOTTOM_THICKNESS + 2), z=BOTTOM_THICKNESS)
s3d.cut(part, cavity)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.join(part, boss)
bore = s3d.cylinder("bore", 2 * BORE_RADIUS, BODY_HEIGHT + 2)
s3d.cut(part, bore)
front_slot = s3d.at(s3d.box("front_slot", FRONT_SLOT_X1 - FRONT_SLOT_X0, 2 * OUTER_HALF_Y + 2, FRONT_SLOT_Z1 - FRONT_SLOT_Z0), x=(FRONT_SLOT_X0 + FRONT_SLOT_X1) / 2, z=(FRONT_SLOT_Z0 + FRONT_SLOT_Z1) / 2)
s3d.cut(part, front_slot)
side_slot = s3d.at(s3d.box("side_slot", 2 * OUTER_HALF_X + 2, SIDE_SLOT_Y1 - SIDE_SLOT_Y0, SIDE_SLOT_Z1 - SIDE_SLOT_Z0), y=(SIDE_SLOT_Y0 + SIDE_SLOT_Y1) / 2, z=(SIDE_SLOT_Z0 + SIDE_SLOT_Z1) / 2)
s3d.cut(part, side_slot)