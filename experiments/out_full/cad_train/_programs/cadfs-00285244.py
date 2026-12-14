import sand3d as s3d

PLATE_WIDTH = 406.4
PLATE_HEIGHT = 304.8
PLATE_THICKNESS = 4.7625

plate = s3d.extrude("ParametricPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(50.8, 177.8, r=5.08), depth=PLATE_THICKNESS)
