import sand3d as s3d

PLATE_WIDTH = 56.6928
PLATE_HEIGHT = 45.7454
PLATE_DEPTH = 7.9756
HOLE_DIAMETER = 2.3876
RECESS_WIDTH = 24.8666
RECESS_HEIGHT = 24.8666
RECESS_DEPTH = 4.9784

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
# Grid of four holes: pitch is twice each centre-to-edge offset.
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 51.7144, 35.7886))
# Recess centre is offset left from the plate centre; its Y centre coincides.
s3d.pocket(plate, s3d.rect(RECESS_WIDTH, RECESS_HEIGHT), depth=RECESS_DEPTH, on=s3d.Frame((-9.8425, 0, PLATE_DEPTH)))