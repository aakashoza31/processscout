import sand3d as s3d

RAIL_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 8.0
FLANGE_HEIGHT = 6.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 2.0

rail = s3d.box("Rail", BASE_WIDTH, BASE_THICKNESS, RAIL_LENGTH)
flange = s3d.at(s3d.box("Flange", BASE_WIDTH, FLANGE_HEIGHT, FLANGE_HEIGHT), z=RAIL_LENGTH)
rail = s3d.join(rail, flange)
s3d.chamfer(rail, CHAMFER_SIZE, edges="bottom")
s3d.chamfer(rail, CHAMFER_SIZE, edges="top")
s3d.fillet(rail, FILLET_RADIUS, edges="top")