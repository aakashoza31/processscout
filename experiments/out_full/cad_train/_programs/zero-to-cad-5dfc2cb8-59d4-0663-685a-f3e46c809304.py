import sand3d as s3d

COVER_WIDTH = 80
COVER_HEIGHT = 60
THICKNESS = 8
MOUNT_HOLE_DIA = 12
CABLE_WIDTH = 10
CABLE_HEIGHT = 20

cover = s3d.extrude("cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT), THICKNESS)
s3d.hole(cover, MOUNT_HOLE_DIA)
s3d.pocket(cover, s3d.rect(CABLE_WIDTH, CABLE_HEIGHT), depth=THICKNESS)