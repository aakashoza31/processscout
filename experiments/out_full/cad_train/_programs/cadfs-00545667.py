import sand3d as s3d

BOX_WIDTH = 60.0
BOX_HEIGHT = 60.0
BOX_DEPTH = 36.0
FRONT_BOSS_RADIUS = 17.5
REAR_BOSS_RADIUS = 17.77
BOSS_LENGTH = 25.0
BORE_DIAMETER = 30.0
body = s3d.box("Body", BOX_WIDTH, BOX_HEIGHT, BOX_DEPTH)
front_boss = s3d.at(s3d.cylinder("FrontBoss", 2 * FRONT_BOSS_RADIUS, BOSS_LENGTH), z=BOX_DEPTH)
rear_boss = s3d.at(s3d.cylinder("RearBoss", 2 * REAR_BOSS_RADIUS, BOSS_LENGTH), z=-BOSS_LENGTH)
s3d.join(body, front_boss, rear_boss)
s3d.hole(body, BORE_DIAMETER, on=s3d.Frame((0, 0, -BOSS_LENGTH)))