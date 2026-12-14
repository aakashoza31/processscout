import sand3d as s3d

KNOB_DIAMETER = 60.0
BASE_HEIGHT = 10.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 8.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
RIB_COUNT = 12
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_DEPTH = 2.0
CHAMFER_SIZE = 0.8

base = s3d.cylinder("Knob", KNOB_DIAMETER, BASE_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_HEIGHT)
rib_profile = s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=CHAMFER_SIZE)
rib = s3d.at(s3d.extrude("Rib", rib_profile, RIB_DEPTH), z=BASE_HEIGHT + BOSS_HEIGHT)
s3d.join(base, boss, rib)