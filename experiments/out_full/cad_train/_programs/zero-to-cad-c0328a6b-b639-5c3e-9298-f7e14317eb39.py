import sand3d as s3d

OUTER_DIA = 80.0
BASE_THK = 5.0
HOLE_DIA = 30.0
HUB_DIA = 40.0
HUB_HT = 8.0
RIB_WIDTH = 8.0
RIB_HT = 4.0
SLOT_LEN = 30.0
SLOT_WID = 4.0
UNDER_RIB_W = 6.0
UNDER_RIB_HT = 2.0
NUM_UNDER_RIBS = 6
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_COUNT = 4
POCKET_DIA = 20.0
POCKET_DEPTH = 2.0

RIB_INNER_RADIUS = OUTER_DIA / 2 - RIB_WIDTH
MOUNT_RADIUS = OUTER_DIA / 2 - RIB_WIDTH / 2
UNDER_RIB_RADIUS = OUTER_DIA / 2 - RIB_WIDTH - UNDER_RIB_W / 2

plate = s3d.cylinder("base", OUTER_DIA, BASE_THK)
s3d.hole(plate, HOLE_DIA)
hub = s3d.at(s3d.cylinder("hub", HUB_DIA, HUB_HT), z=BASE_THK)
s3d.join(plate, hub)
s3d.pocket(plate, s3d.circle(POCKET_DIA), depth=POCKET_DEPTH, on=plate.face("top"))
rim = s3d.tube("peripheral rib", OUTER_DIA, 2 * RIB_INNER_RADIUS, RIB_HT)
rim = s3d.at(rim, z=BASE_THK)
s3d.join(plate, rim)
slot = s3d.at(s3d.box("clearance slot", SLOT_LEN, SLOT_WID, RIB_HT / 2), z=BASE_THK + HUB_HT - RIB_HT / 2)
s3d.cut(plate, slot)
under_ribs = s3d.grid(1, 1).move(x=UNDER_RIB_RADIUS)
# The underside recesses are repeated radial rectangular pockets.
recess_tool = s3d.at(s3d.box("underside rib pocket", UNDER_RIB_W, UNDER_RIB_HT, UNDER_RIB_HT), z=0)
s3d.cut(plate, s3d.at(recess_tool, on=s3d.ring(NUM_UNDER_RIBS, UNDER_RIB_RADIUS)))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_RADIUS))