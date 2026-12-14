import sand3d as s3d

BACK_WIDTH = 80
BACK_HEIGHT = 30
FRONT_WIDTH = 70
FRONT_HEIGHT = 25
FRONT_ANGLE = 15
DEPTH = 20
MOUNT_SPACING = 40
HOLE_DIAMETER = 5
HOLE_HEAD_DIAMETER = 9
HOLE_HEAD_ANGLE = 90
HOLE_DEPTH = 15
SLOT_WIDTH = 12
SLOT_HEIGHT = 6
SLOT_DEPTH = 8
SLOT_OFFSET_Y = 5
SLOT_FILLET = 0.5
PROTECT_FILLET = 1.0

back = s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), on=s3d.Frame((0, 10, 15), normal=(0, -1, 0), up=(0, 0, 1)))
front = s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), on=s3d.Frame((0, -10, 15)), rx=90)
part = s3d.loft("WallMountHolder", back, front)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, csk=(HOLE_HEAD_DIAMETER, HOLE_HEAD_ANGLE), on=[(-MOUNT_SPACING / 2, 0), (MOUNT_SPACING / 2, 0)])
end = s3d.Frame((0, 10, 15), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(part, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=end.move(z=SLOT_OFFSET_Y))
s3d.chamfer(part, PROTECT_FILLET, edges="all", angle=35)