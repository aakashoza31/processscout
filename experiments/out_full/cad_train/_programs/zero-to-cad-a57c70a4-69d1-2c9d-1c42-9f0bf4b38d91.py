import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
CAP_HEIGHT = 30.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 56.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
RIB_COUNT = 6
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 5.0

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.hole(cap, OUTER_DIAMETER - 2 * WALL_THICKNESS, depth=CAP_HEIGHT - WALL_THICKNESS, on=cap.face("top"))
slot = s3d.extrude("Vent slot", s3d.rect(OUTER_DIAMETER + 2, VENT_SLOT_WIDTH), CAP_HEIGHT)
s3d.cut(cap, slot)

boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=OUTER_DIAMETER / 2 - WALL_THICKNESS + BOSS_DIAMETER / 2, z=CAP_HEIGHT - BOSS_HEIGHT)
s3d.join(cap, boss)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2), z=CAP_HEIGHT - RIB_HEIGHT)
s3d.join(cap, ribs)