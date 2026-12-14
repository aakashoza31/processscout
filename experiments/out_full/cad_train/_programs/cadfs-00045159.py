import sand3d as s3d

PLATE_WIDTH = 1.27
PLATE_HEIGHT = 30.9245
PLATE_DEPTH = 10.16
FILLET_RADIUS = 5.08
plate = s3d.extrude("ParametricPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH)
plate = s3d.at(plate, z=0)
