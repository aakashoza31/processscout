import sand3d as s3d

PLATE_LENGTH = 1750
PLATE_WIDTH = 860
PLATE_THICKNESS = 12
HOLE_LEFT = 360
HOLE_RIGHT = 800
HOLE_WIDTH = 710

plate = s3d.box("ParametricPlate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(HOLE_RIGHT - HOLE_LEFT, HOLE_WIDTH), PLATE_THICKNESS)
opening = s3d.at(opening, x=(HOLE_LEFT + HOLE_RIGHT) / 2)
s3d.cut(plate, opening)