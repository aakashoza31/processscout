import sand3d as s3d
LENGTH = 100.0
WIDTH = 40.0
THICKNESS = 8.0
CHANNEL_WIDTH = 15.0
CHANNEL_DEPTH = 3.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_SPACING = 7.0
BOSS_DIAMETER = 12.0
BOSS_DEPTH = 4.0
CHAMFER_DIST = 1.0
body = s3d.box("Body", LENGTH, WIDTH, THICKNESS)
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, LENGTH, RIB_HEIGHT), on=s3d.grid(6, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(body, ribs)
s3d.pocket(body, s3d.rect(LENGTH + 2 * THICKNESS, CHANNEL_WIDTH), depth=CHANNEL_DEPTH, on=body.face("top"))
s3d.hole(body, BOSS_DIAMETER, depth=BOSS_DEPTH, on=body.face("top"))
s3d.chamfer(body, CHAMFER_DIST, edges="top")