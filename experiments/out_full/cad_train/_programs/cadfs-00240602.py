import sand3d as s3d

PLATE_WIDTH = 110.0
PLATE_LENGTH = 350.0
PLATE_DEPTH = 25.4
FILLET_RADIUS = 3.81

plate = s3d.box("FilletedPlate", PLATE_WIDTH, PLATE_LENGTH, PLATE_DEPTH)
s3d.fillet(plate, FILLET_RADIUS, edges="all")