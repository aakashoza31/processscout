import sand3d as s3d

CAP_HEIGHT = 30
OUTER_DIAMETER = 80
WALL_THICKNESS = 5
SLOT_LENGTH = 15
SLOT_DEPTH = WALL_THICKNESS / 2
BOSS_DIAMETER = 12
BOSS_HEIGHT = 6
CHAMFER_SIZE = 1
SEAL_BORE_DIAMETER = 20

cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.hole(cap, SEAL_BORE_DIAMETER)
relief = s3d.cylinder("relief", OUTER_DIAMETER - 2 * SLOT_DEPTH, SLOT_LENGTH)
s3d.cut(cap, relief)
boss_radius = BOSS_DIAMETER / 2
boss_center_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS - boss_radius - 2
straight_height = BOSS_HEIGHT - CHAMFER_SIZE
boss = s3d.cylinder("boss", BOSS_DIAMETER, straight_height)
bosses = s3d.at(boss, on=s3d.ring(3, boss_center_radius), z=CAP_HEIGHT)
cap = s3d.join(cap, bosses)
cap_top = s3d.cone("boss_chamfer", BOSS_DIAMETER, CHAMFER_SIZE, d2=BOSS_DIAMETER - 2 * CHAMFER_SIZE)
caps = s3d.at(cap_top, on=s3d.ring(3, boss_center_radius), z=CAP_HEIGHT + straight_height)
s3d.join(cap, caps)