import sand3d as s3d

FLANGE_WIDTH = 15.0
FLANGE_THICKNESS = 4.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

flange = s3d.extrude("Flange", s3d.rect(FLANGE_WIDTH, FLANGE_WIDTH), FLANGE_THICKNESS)
flange = s3d.fillet(flange, FILLET_RADIUS, edges="side")
flange = s3d.chamfer(flange, CHAMFER_DISTANCE, edges="all")
flange = s3d.at(flange, z=0)