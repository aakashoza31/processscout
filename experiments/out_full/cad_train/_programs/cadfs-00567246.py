import sand3d as s3d

PLATE_WIDTH = 180
PLATE_HEIGHT = 180
THICKNESS = 0.2
plate = s3d.extrude("ExtrudedPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), THICKNESS)
