import sand3d as s3d
import math

CAP_DIAMETER = 60
CAP_HEIGHT = 30
WALL_THICKNESS = 5
BOTTOM_THICKNESS = 4
SEAL_BOSS_RADIUS = 20
SEAL_BOSS_HEIGHT = 2
TAB_LENGTH = 30
TAB_WIDTH = 10
TAB_THICKNESS = WALL_THICKNESS
MOUNT_HOLE_DIA = 6
RIB_WIDTH = 4
RIB_HEIGHT = 8
RIB_SPACING = 15
CHAMFER_DIST = TAB_THICKNESS * math.tan(math.radians(15))

base = s3d.at(s3d.cylinder("bottom", CAP_DIAMETER, BOTTOM_THICKNESS), x=-7.5)
body = s3d.at(s3d.tube("shell", CAP_DIAMETER, CAP_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT), x=-7.5)
s3d.join(base, body)
tab = s3d.extrude("tab", s3d.poly([(7.5, -5), (37.5 - CHAMFER_DIST, -5), (37.5, -5 + CHAMFER_DIST), (37.5, 5 - CHAMFER_DIST), (37.5 - CHAMFER_DIST, 5), (7.5, 5)]), CAP_HEIGHT)
s3d.join(base, tab)
boss = s3d.at(s3d.cylinder("seal boss", 2 * SEAL_BOSS_RADIUS, SEAL_BOSS_HEIGHT), x=-7.5, z=BOTTOM_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, MOUNT_HOLE_DIA, on=(37.5, 0))
rib = s3d.extrude("rib", s3d.rect(RIB_HEIGHT, RIB_WIDTH), BOTTOM_THICKNESS + CAP_HEIGHT)
rib = s3d.at(rib, x=13.5, z=BOTTOM_THICKNESS + RIB_SPACING / 2)
rib2 = s3d.at(s3d.copy(rib), z=BOTTOM_THICKNESS + RIB_SPACING + RIB_SPACING / 2)
s3d.join(base, rib, rib2)
