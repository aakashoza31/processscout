import sand3d as s3d

BASE_WIDTH = 100.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 12.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_RADIUS = 4.0
MOUNT_HOLE_OFFSET = 5.0
POCKET_WIDTH = 60.0
POCKET_LENGTH = 40.0
POCKET_DEPTH = 6.0
CENTRAL_BOSS_RADIUS = 8.0
CENTRAL_BOSS_HEIGHT = 12.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0

base = s3d.box("Base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE)
s3d.hole(base, MOUNT_HOLE_RADIUS * 2, on=s3d.grid(2, 2, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=base.face("top"))
boss = s3d.at(s3d.cylinder("boss", CENTRAL_BOSS_RADIUS * 2, CENTRAL_BOSS_HEIGHT))
s3d.join(base, boss)
rib_profile = s3d.poly([(0, 0), (RIB_THICKNESS, 0), (RIB_THICKNESS / 2, RIB_HEIGHT)])
positive = s3d.extrude("positive rib", rib_profile, BASE_THICKNESS, on=s3d.Frame((BASE_WIDTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
negative_profile = s3d.poly([(0, 0), (-RIB_THICKNESS, 0), (-RIB_THICKNESS / 2, RIB_HEIGHT)])
negative = s3d.extrude("negative rib", negative_profile, BASE_THICKNESS, on=s3d.Frame((-BASE_WIDTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(base, positive, negative)
s3d.transform(base, x=-6)