import sand3d as s3d
OUTER_DIAMETER = 70.0
BASE_THICKNESS = 5.0
LIP_THICKNESS = 3.0
LIP_HEIGHT = 4.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
SLOT_COUNT = 8
SLOT_WIDTH = 2.0
SLOT_LENGTH = 10.0
SLOT_DEPTH = 3.0
SLOT_RADIUS_OFFSET = 1.0
CHAMFER = 0.5
outer_r = OUTER_DIAMETER / 2
lip_outer_r = outer_r + LIP_THICKNESS
lip_top = BASE_THICKNESS + LIP_HEIGHT
slot_radius = outer_r + LIP_THICKNESS / 2 + SLOT_RADIUS_OFFSET
profile = [(0, 0), (0, BOSS_HEIGHT), (BOSS_DIAMETER / 2, BOSS_HEIGHT), (BOSS_DIAMETER / 2, BASE_THICKNESS), (outer_r, BASE_THICKNESS), (outer_r, lip_top - CHAMFER), (outer_r + CHAMFER, lip_top), (lip_outer_r - CHAMFER, lip_top), (lip_outer_r, lip_top - CHAMFER), (lip_outer_r, 0)]
part = s3d.revolve("Part", profile)
slots = s3d.at(s3d.box("Slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH), on=s3d.ring(SLOT_COUNT, slot_radius), z=lip_top - SLOT_DEPTH)
s3d.cut(part, slots)