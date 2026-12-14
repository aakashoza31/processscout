import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
BASE_FILLET = 2.0
BASE_CHAMFER = 0.5
RIM_HEIGHT = 8.0
HEX_RADIUS = 30.0
RIM_FILLET = 1.5
POCKET_WIDTH = 40.0
POCKET_DEPTH = 30.0
POCKET_CUT_DEPTH = 4.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 5.0
HOLE_DIAMETER = 4.0
CUTTER_EXTRA = 1.0
BEVEL_SEGMENTS = 6

rim = s3d.extrude("rim", s3d.polygon(6, HEX_RADIUS * 2), RIM_HEIGHT)
rim = s3d.at(rim, z=BASE_THICKNESS)
rim = s3d.fillet(rim, RIM_FILLET, edges="side")
rim = s3d.pocket(rim, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_CUT_DEPTH, on=rim.face("top"))
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
boss = s3d.at(boss, z=BASE_THICKNESS + RIM_HEIGHT)
s3d.join(rim, boss)
s3d.hole(rim, HOLE_DIAMETER, on=[(-30.0, -20.0), (30.0, -20.0), (-30.0, 20.0), (30.0, 20.0), (-15.0, 0.0), (15.0, 0.0), (0.0, -10.0), (0.0, 10.0)])
s3d.chamfer(rim, 0.3, edges="top", angle=30.0)