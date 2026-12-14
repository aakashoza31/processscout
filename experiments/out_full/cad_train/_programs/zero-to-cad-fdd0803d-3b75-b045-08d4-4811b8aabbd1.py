import sand3d as s3d

LEVER_LENGTH = 80
BASE_WIDTH = 20
BASE_HEIGHT = 8
OFFSET_WIDTH = 12
OFFSET_HEIGHT = 8
FILLET_RADIUS = 1

lever = s3d.loft("lever_body",
    s3d.at(s3d.rect(BASE_HEIGHT, BASE_WIDTH), x=0, ry=90),
    s3d.at(s3d.rect(OFFSET_HEIGHT, OFFSET_WIDTH), x=LEVER_LENGTH, ry=90))
s3d.fillet(lever, FILLET_RADIUS, edges="start end")
s3d.at(lever, x=-LEVER_LENGTH / 2, z=BASE_HEIGHT / 2)