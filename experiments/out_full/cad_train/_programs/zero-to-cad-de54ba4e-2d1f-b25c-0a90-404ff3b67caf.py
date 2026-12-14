import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
COVER_THICKNESS = 6.0
CORNER_RADIUS = 5.0
CHAMFER_SIZE = 1.0

cover = s3d.extrude("cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT, r=CORNER_RADIUS), COVER_THICKNESS)
s3d.chamfer(cover, CHAMFER_SIZE, edges="top")