import sand3d as s3d
BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 10
FILLET_RADIUS = 0.5
box = s3d.extrude("rounded_box", s3d.rect(BOX_LENGTH, BOX_WIDTH, r=FILLET_RADIUS), BOX_HEIGHT)