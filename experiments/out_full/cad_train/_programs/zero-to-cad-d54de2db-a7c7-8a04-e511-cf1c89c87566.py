import sand3d as s3d

BOX_LENGTH = 20
BOX_WIDTH = 20
BOX_HEIGHT = 5
FILLET_RADIUS = 1

box = s3d.extrude("FilletedBox", s3d.rect(BOX_LENGTH, BOX_WIDTH, r=FILLET_RADIUS), BOX_HEIGHT)
