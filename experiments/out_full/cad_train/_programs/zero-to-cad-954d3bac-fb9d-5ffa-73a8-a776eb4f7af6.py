import sand3d as s3d

CYLINDER_HEIGHT = 8
CYLINDER_RADIUS = 20
POCKET_WIDTH = 5
POCKET_LENGTH = 5
POCKET_DEPTH = 4

part = s3d.cylinder("Part", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=part.face("top"))