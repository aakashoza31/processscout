import sand3d as s3d

PLATE_X = 100
PLATE_Y = 80
PLATE_Z = 8
RECESS_X = 80
RECESS_Y = 60
RECESS_DEPTH = 3
SLOT_X = 24
SLOT_Y = 5
SLOT_PITCH = 11
HOLE_D = 5
HOLE_X = 35
HOLE_Y = 25

plate = s3d.box("plate", PLATE_X, PLATE_Y, PLATE_Z)
s3d.pocket(plate, s3d.rect(RECESS_X, RECESS_Y), depth=RECESS_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_D, on=s3d.grid(2, 2, HOLE_X * 2, HOLE_Y * 2))
s3d.hole(plate, SLOT_Y, depth=PLATE_Z, on=s3d.grid(1, 5, 0, SLOT_PITCH))