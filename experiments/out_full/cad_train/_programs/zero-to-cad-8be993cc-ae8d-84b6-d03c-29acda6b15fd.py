import sand3d as s3d

OUTER_DIA = 80.0
PLATE_THK = 5.0
BOSS_DIA = 15.0
BOSS_HT = 3.0
BLIND_HOLE_DIA = 8.0
BLIND_HOLE_DEPTH = 2.5
CHAMFER = 0.5
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_RADIUS = OUTER_DIA / 2 - 10.0
RIB_WIDTH = 6.0
RIB_LENGTH = 15.0
RIB_HT = 2.0
RIB_OFFSET = OUTER_DIA / 2 - RIB_WIDTH / 2 - 5.0

plate = s3d.cylinder("plate", OUTER_DIA, PLATE_THK)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HT), z=PLATE_THK)
s3d.join(plate, boss)
plate = s3d.at(plate, z=RIB_HT)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=plate.face("top"))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS, angle=90).move(z=RIB_HT))
ribs = s3d.at(s3d.extrude("underside ribs", s3d.rect(RIB_WIDTH, RIB_LENGTH, chamfer=CHAMFER), RIB_HT), on=[s3d.Frame((RIB_OFFSET, 0, 0)), s3d.Frame((-RIB_OFFSET, 0, 0)), s3d.Frame((0, RIB_OFFSET, 0)), s3d.Frame((0, -RIB_OFFSET, 0))])
s3d.join(plate, ribs)