import sand3d as s3d

PLATE_SIDE = 300.0
PLATE_THICKNESS = 18.0
RECESS_SIDE = 150.0
RECESS_DEPTH = 10.0

plate = s3d.box("plate", PLATE_SIDE, PLATE_SIDE, PLATE_THICKNESS)
plate = s3d.pocket(plate, s3d.rect(RECESS_SIDE, RECESS_SIDE), depth=RECESS_DEPTH, on=plate.face("top"))