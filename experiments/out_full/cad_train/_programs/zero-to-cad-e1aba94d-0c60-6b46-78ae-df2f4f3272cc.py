import sand3d as s3d

HEX_RADIUS = 46.0
COVER_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_DEPTH = 4.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 15.0
SLOT_RADIUS = 30.0
NUM_SLOTS = 12
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 35.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_LENGTH = 2 * HEX_RADIUS

cover = s3d.extrude("Cover", s3d.polygon(6, HEX_RADIUS), COVER_THICKNESS)
s3d.chamfer(cover, CHAMFER_SIZE, edges="side")
s3d.pocket(cover, s3d.circle(BOSS_DIAMETER), depth=BOSS_DEPTH, on=cover.face("top"))
rib_x = s3d.at(s3d.box("UndersideRibX", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
rib_y = s3d.at(s3d.box("UndersideRibY", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(cover, rib_x, rib_y)