import sand3d as s3d

MAIN_WIDTH = 394
MAIN_HEIGHT = 343
MAIN_DEPTH = 10
MAIN_CORNER_RADIUS = 3
FLANGE_WIDTH = 404
FLANGE_HEIGHT = 353
FLANGE_DEPTH = 3
FLANGE_CORNER_RADIUS = 5

main = s3d.extrude("ParametricPlate", s3d.rect(MAIN_WIDTH, MAIN_HEIGHT, r=MAIN_CORNER_RADIUS), MAIN_DEPTH)
flange = s3d.extrude("Flange", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT, r=FLANGE_CORNER_RADIUS), FLANGE_DEPTH)
flange = s3d.at(flange, z=0)
main = s3d.at(main, z=FLANGE_DEPTH)
plate = s3d.join(flange, main)
plate = s3d.at(plate, z=0)
