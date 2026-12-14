import sand3d as s3d

BASE_DIA = 60.0
STEP_DIA = 40.0
CAP_TOTAL_HEIGHT = 30.0
STEP_HEIGHT = 10.0
BOSS_DIA = 15.0
BOSS_HEIGHT = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 5.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 5.0
CHAMFER_DIST = 1.0

cap = s3d.cylinder("cap", BASE_DIA, STEP_HEIGHT)
step = s3d.at(s3d.cylinder("step", STEP_DIA, CAP_TOTAL_HEIGHT - STEP_HEIGHT), z=STEP_HEIGHT)
s3d.join(cap, step)
boss_lower = s3d.at(s3d.cylinder("boss lower", BOSS_DIA, BOSS_HEIGHT - CHAMFER_DIST), z=CAP_TOTAL_HEIGHT)
boss_top = s3d.at(s3d.cone("boss chamfer", BOSS_DIA, CHAMFER_DIST, d2=BOSS_DIA - 2 * CHAMFER_DIST), z=CAP_TOTAL_HEIGHT + BOSS_HEIGHT - CHAMFER_DIST)
s3d.join(cap, boss_lower, boss_top)
rib_z = STEP_HEIGHT + (CAP_TOTAL_HEIGHT - STEP_HEIGHT) / 2 - RIB_HEIGHT / 2
rib_outer = s3d.at(s3d.cylinder("rib outer", STEP_DIA + 2 * RIB_WIDTH, RIB_HEIGHT), z=rib_z)
rib_inner = s3d.at(s3d.cylinder("rib inner", STEP_DIA, RIB_HEIGHT), z=rib_z)
rib = s3d.cut(rib_outer, rib_inner)
s3d.join(cap, rib)
slot = s3d.at(s3d.box("slot cutter", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH), z=STEP_HEIGHT + (CAP_TOTAL_HEIGHT - STEP_HEIGHT) / 2 - SLOT_LENGTH / 2)
slot = s3d.at(slot, on=s3d.ring(4, STEP_DIA / 2 + SLOT_DEPTH))
s3d.cut(cap, slot)