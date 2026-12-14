import sand3d as s3d
BODY_RADIUS = 11.1
BODY_START = -115.7
BODY_LENGTH = 235.8
FRONT_BOSS_RADIUS = 5.5
FRONT_BOSS_LENGTH = 14.6
REAR_SHAFT_RADIUS = 3.0
REAR_BORE_RADIUS = 2.0
REAR_SHAFT_LENGTH = 19.0
KEY_RADIUS = 5.31
KEY_FLAT = 4.6
KEY_DEPTH = 1.9
RELIEF_LENGTH = 120.0
RELIEF_WIDTH = 6.3
RELIEF_DEPTH = 1.0
body = s3d.at(s3d.cylinder("Body", BODY_RADIUS * 2, BODY_LENGTH), x=BODY_START, z=BODY_RADIUS, ry=90)
front_boss = s3d.at(s3d.cylinder("FrontBoss", FRONT_BOSS_RADIUS * 2, FRONT_BOSS_LENGTH), x=BODY_START + BODY_LENGTH, z=BODY_RADIUS, ry=90)
s3d.join(body, front_boss)
rear_shaft = s3d.at(s3d.cylinder("RearShaft", REAR_SHAFT_RADIUS * 2, REAR_SHAFT_LENGTH), x=BODY_START - REAR_SHAFT_LENGTH, z=BODY_RADIUS, ry=90)
s3d.join(body, rear_shaft)
rear_bore = s3d.at(s3d.cylinder("RearBore", REAR_BORE_RADIUS * 2, REAR_SHAFT_LENGTH), x=BODY_START - REAR_SHAFT_LENGTH, z=BODY_RADIUS, ry=90)
s3d.cut(body, rear_bore)
key = s3d.extrude("FrontKey", s3d.polygon(6, KEY_RADIUS * 2), KEY_DEPTH)
key = s3d.at(key, x=BODY_START + BODY_LENGTH - KEY_DEPTH, y=0, z=BODY_RADIUS, ry=90)
s3d.join(body, key)
relief = s3d.box("LongitudinalRelief", RELIEF_LENGTH, RELIEF_WIDTH, RELIEF_DEPTH)
relief = s3d.at(relief, x=BODY_START + BODY_LENGTH / 2, y=0, z=BODY_RADIUS - RELIEF_DEPTH / 2, ry=90)
s3d.cut(body, relief)