import sand3d as s3d

TRAY_LENGTH = 100.0
TRAY_WIDTH = 80.0
TRAY_HEIGHT = 15.0
WALL_THICKNESS = 2.0
CHANNEL_WIDTH = 30.0
CHANNEL_DEPTH = 6.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0
CHAMFER_DIM = 0.5

base = s3d.extrude("Tray", s3d.rect(TRAY_LENGTH, TRAY_WIDTH, chamfer=CHAMFER_DIM), TRAY_HEIGHT)
s3d.pocket(base, s3d.rect(TRAY_LENGTH, CHANNEL_WIDTH), CHANNEL_DEPTH, on=base.face("top"))
rib = s3d.box("Side rib", RIB_THICKNESS, WALL_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, z=(TRAY_HEIGHT - RIB_HEIGHT) / 2)
positive_ribs = s3d.at(s3d.copy(rib), on=s3d.grid(6, 1, RIB_SPACING).move(y=TRAY_WIDTH / 2 + WALL_THICKNESS / 2))
negative_ribs = s3d.at(rib, on=s3d.grid(6, 1, RIB_SPACING).move(y=-TRAY_WIDTH / 2 - WALL_THICKNESS / 2))
s3d.join(base, positive_ribs, negative_ribs)