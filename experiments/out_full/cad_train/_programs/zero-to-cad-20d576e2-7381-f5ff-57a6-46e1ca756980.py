import sand3d as s3d
COVER_WIDTH = 60
COVER_HEIGHT = 40
COVER_THICKNESS = 8
OUTER_CHAMFER = 1.0
TAB_OFFSET = 5
TAB_REDUCTION = 10
CAVITY_WIDTH = 30
CAVITY_HEIGHT = 20
CAVITY_DEPTH = 10
CAVITY_INSET = 2
CAVITY_FILLET = 0.5
MOUNT_HOLE_DIAM = 3.2
HOLE_SPACING = 30
HOLE_OFFSET = 2

front = s3d.at(s3d.rect(COVER_WIDTH, COVER_HEIGHT), on=s3d.Frame((0, -COVER_THICKNESS / 2, COVER_HEIGHT / 2), normal=(0, 1, 0)))
back = s3d.at(s3d.rect(COVER_WIDTH, COVER_HEIGHT - TAB_REDUCTION), on=s3d.Frame((0, COVER_THICKNESS / 2, COVER_HEIGHT / 2 + TAB_OFFSET), normal=(0, 1, 0)))
cover = s3d.loft("WallMountCover", front, back)
s3d.chamfer(cover, OUTER_CHAMFER, edges="all")
s3d.pocket(cover, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=CAVITY_DEPTH, on=s3d.Frame((0, 0, COVER_HEIGHT - CAVITY_INSET)))
s3d.hole(cover, MOUNT_HOLE_DIAM, on=s3d.grid(2, 1, HOLE_SPACING, on=s3d.Frame((0, 0, HOLE_OFFSET), normal=(0, 1, 0))))