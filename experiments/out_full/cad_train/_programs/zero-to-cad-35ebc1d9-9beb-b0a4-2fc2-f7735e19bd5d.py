import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 10
SLOT_WIDTH = 5
SLOT_DEPTH = 20
SLOT_EXTRUSION = 12

part = s3d.box("Part", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.pocket(part, s3d.rect(SLOT_WIDTH, SLOT_DEPTH), depth=BOX_HEIGHT / 2, on=part.face("top"))