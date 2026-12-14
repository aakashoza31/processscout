import sand3d as s3d
OUTER_DIAMETER = 60.0
HEIGHT = 30.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
RIB_COUNT = 6
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 20.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 5.0
FILLET_RADIUS = 1.0

base = s3d.cylinder("ParametricPart", OUTER_DIAMETER, HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=HEIGHT)
s3d.join(base, boss)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), SLOT_DEPTH)
slot = s3d.at(slot, z=HEIGHT + BOSS_HEIGHT - SLOT_DEPTH)
s3d.cut(base, slot)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 + RIB_THICKNESS / 2))
s3d.join(base, ribs)