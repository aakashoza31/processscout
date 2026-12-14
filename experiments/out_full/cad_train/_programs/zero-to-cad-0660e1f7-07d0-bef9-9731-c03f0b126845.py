import sand3d as s3d
KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 15.0
KNURL_HEIGHT = 3.0
KNURL_DEPTH = 2.0
KNURL_THICKNESS = 5.0
KNURL_COUNT = 16
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 5.0
CHAMFER_SIZE = 1.0
SENSOR_HOLE_DIAMETER = 2.0
base = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=KNOB_HEIGHT)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
s3d.join(base, boss)
knurls = s3d.at(s3d.box("Knurl", KNURL_DEPTH, KNURL_HEIGHT, KNURL_THICKNESS), on=s3d.ring(KNURL_COUNT, KNOB_OUTER_RADIUS - KNURL_DEPTH / 2), z=KNOB_HEIGHT / 2)
s3d.join(base, knurls)
s3d.hole(base, SENSOR_HOLE_DIAMETER)