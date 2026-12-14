import sand3d as s3d

FLANGE_SIZE = 80.0
FLANGE_THICKNESS = 8.0
HOLE_DIA = 10.0

flange = s3d.extrude("Flange", s3d.rect(FLANGE_SIZE, FLANGE_SIZE), FLANGE_THICKNESS)
s3d.hole(flange, HOLE_DIA)
