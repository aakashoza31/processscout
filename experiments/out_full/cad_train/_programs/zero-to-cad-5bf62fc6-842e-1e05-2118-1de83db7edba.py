import sand3d as s3d

LENGTH = 120
WIDTH = 40
THICKNESS = 8
PLATE_LENGTH = 80
TAB_WIDTH = 20
HOLE_D = 5
SLOT_LENGTH = 20
SLOT_WIDTH = 6

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_LENGTH, WIDTH), THICKNESS), x=LENGTH / 2 - PLATE_LENGTH / 2)
tab = s3d.at(s3d.extrude("tab", s3d.rect(LENGTH - PLATE_LENGTH, TAB_WIDTH), THICKNESS), x=-PLATE_LENGTH / 2)
s3d.join(plate, tab)
s3d.hole(plate, HOLE_D, on=[s3d.Frame((LENGTH / 2 - 14, 0, 0))])
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=[s3d.Frame((LENGTH / 2 - 42, 0, THICKNESS))])