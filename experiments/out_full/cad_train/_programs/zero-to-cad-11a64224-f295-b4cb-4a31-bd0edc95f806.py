import sand3d as s3d

KNOB_BODY_RADIUS = 30.0
KNOB_BODY_HEIGHT = 20.0
SHOULDER_HEIGHT = 10.0
SHOULDER_TOP_RADIUS = 15.0
CENTRAL_SHAFT_RADIUS = 5.0
KEYWAY_WIDTH = 6.0
RIM_CHAMFER = 1.5
RIB_WIDTH = 12.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 4.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 5.0

body = s3d.cylinder("Knob", KNOB_BODY_RADIUS * 2, KNOB_BODY_HEIGHT)
shoulder = s3d.at(s3d.cone("Shoulder", KNOB_BODY_RADIUS * 2, SHOULDER_HEIGHT, d2=SHOULDER_TOP_RADIUS * 2), z=KNOB_BODY_HEIGHT)
s3d.join(body, shoulder)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=KNOB_BODY_RADIUS, z=KNOB_BODY_HEIGHT / 2)
s3d.join(body, rib)
pocket = s3d.at(s3d.box("Pocket", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH), x=-KNOB_BODY_RADIUS-POCKET_DEPTH, z=KNOB_BODY_HEIGHT/2)
s3d.cut(body, pocket)
boss_straight_height = BOSS_HEIGHT - RIM_CHAMFER
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS*2, boss_straight_height), z=KNOB_BODY_HEIGHT+SHOULDER_HEIGHT)
s3d.join(body, boss)
boss_top = s3d.at(s3d.cone("BossChamfer", BOSS_RADIUS*2, RIM_CHAMFER, d2=(BOSS_RADIUS-RIM_CHAMFER)*2), z=KNOB_BODY_HEIGHT+SHOULDER_HEIGHT+boss_straight_height)
s3d.join(body, boss_top)