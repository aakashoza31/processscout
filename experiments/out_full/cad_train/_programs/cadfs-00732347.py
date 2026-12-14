import sand3d as s3d
PLATE_THICKNESS = 2.2
CORNER_RADIUS = 5.0
SLOT_CORNER_RADIUS = 2.0
PLATE = s3d.extrude("Bracket", s3d.rect(35, 43, r=CORNER_RADIUS), PLATE_THICKNESS)
NOTCH = s3d.box("open notch tool", 16, 25, PLATE_THICKNESS + 2)
NOTCH = s3d.at(NOTCH, y=-9.0)
s3d.cut(PLATE, NOTCH)
SLOT = s3d.extrude("slot tool", s3d.slot(18.56, 5.27), PLATE_THICKNESS + 2)
SLOT = s3d.at(SLOT, y=14.34)
s3d.cut(PLATE, SLOT)
