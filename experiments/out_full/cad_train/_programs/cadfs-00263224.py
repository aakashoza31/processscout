import sand3d as s3d

BASE_SIDE = 25.0
BASE_HEIGHT = 10.0
SHELL_THICKNESS = 2.0
OUTER_RADIUS = 10.0
INNER_RADIUS = 8.0
RING_HEIGHT = 7.0
SLOT_X_START = 9.07
SLOT_X_END = 17.53
SLOT_Z_BOTTOM = 2.79
SLOT_Z_TOP = 4.93
SEGMENT_COUNT = 96

base = s3d.box("Base", BASE_SIDE, BASE_SIDE, BASE_HEIGHT)
cavity_side = BASE_SIDE - 2.0 * SHELL_THICKNESS
cavity_height = BASE_HEIGHT - SHELL_THICKNESS
cavity = s3d.at(s3d.box("Shell cavity", cavity_side, cavity_side, cavity_height), z=SHELL_THICKNESS)
s3d.cut(base, cavity)
boss = s3d.at(s3d.cylinder("Cylindrical boss", 2.0 * OUTER_RADIUS, RING_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, 2.0 * INNER_RADIUS)
slot_width = SLOT_X_END - SLOT_X_START
slot_height = SLOT_Z_TOP - SLOT_Z_BOTTOM
slot = s3d.at(s3d.box("Side slot", slot_width, BASE_SIDE + 2.0 * SHELL_THICKNESS, slot_height), x=(SLOT_X_START + SLOT_X_END) / 2.0 - BASE_SIDE / 2.0, z=(SLOT_Z_BOTTOM + SLOT_Z_TOP) / 2.0)
s3d.cut(base, slot)