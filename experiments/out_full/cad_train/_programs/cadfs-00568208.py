import sand3d as s3d

WIDTH = 348.46
HEIGHT = 1058.8625
PLATE_THICKNESS = 19.05
EXTRUSION_OFFSET = 25.4
BORDER = 50.8
POCKET_DEPTH = 4.7625

plate = s3d.extrude("ParametricPlate", s3d.rect(WIDTH, HEIGHT), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(WIDTH - 2 * BORDER, HEIGHT - 2 * BORDER), depth=POCKET_DEPTH, on=plate.face("top"))