import sand3d as s3d

OUTER_DIA = 60.0
CAP_HEIGHT = 20.0
WALL_THK = 4.0
CHAMFER_DIST = 0.2
VENT_WIDTH = 30.0
VENT_HEIGHT = 10.0
VENT_DEPTH = 2.0
SLOT_WIDTH = 2.0
SLOT_HEIGHT = VENT_HEIGHT - 4.0
SLOT_SPACING = 5.0
BOSS_DIA = 15.0
BOSS_HEIGHT = 5.0
RIB_THK = 2.0
MOUNT_HOLE_DIA = 4.0

cap = s3d.cylinder("Cap", OUTER_DIA, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIA - 2 * WALL_THK, CAP_HEIGHT - 2 * WALL_THK), z=WALL_THK)
s3d.cut(cap, cavity)
s3d.chamfer(cap, CHAMFER_DIST, angle=1)
s3d.pocket(cap, s3d.rect(VENT_WIDTH, VENT_HEIGHT), depth=VENT_DEPTH, on=cap.face("top"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=WALL_THK)
rib = s3d.at(s3d.box("Rib", RIB_THK, CAP_HEIGHT - 2 * WALL_THK, RIB_THK), x=OUTER_DIA / 2 - WALL_THK - RIB_THK / 2, z=WALL_THK)
s3d.join(cap, boss, rib)
s3d.hole(cap, MOUNT_HOLE_DIA, on=s3d.ring(4, OUTER_DIA / 2 - WALL_THK - 5.0))