import sand3d as s3d
PLATE_THICKNESS = 5.0
LEG_A_WIDTH = 30.0
LEG_A_LENGTH = 80.0
LEG_B_LENGTH = 60.0
LEG_B_WIDTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 20.0
POCKET_HEIGHT = 3.0
CHAMFER_DISTANCE = 1.0
HOLE_DIA = 4.0
HOLE_SPACING_A = 25.0
HOLE_SPACING_B = 25.0
NUM_HOLES_A = 2
NUM_HOLES_B = 1
plate = s3d.extrude("plate_a", s3d.rect(LEG_A_WIDTH, LEG_A_LENGTH), PLATE_THICKNESS)
arm = s3d.extrude("plate_b", s3d.rect(LEG_B_LENGTH, LEG_B_WIDTH), PLATE_THICKNESS)
s3d.join(plate, arm)
pocket_tool = s3d.at(s3d.box("pocket_tool", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT), x=LEG_A_WIDTH / 2, y=LEG_B_WIDTH / 2, z=PLATE_THICKNESS / 2 - POCKET_HEIGHT / 2)
s3d.cut(plate, pocket_tool)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
s3d.hole(plate, HOLE_DIA, on=[(0, LEG_A_LENGTH / 2 - HOLE_SPACING_A / 2), (LEG_B_LENGTH / 2, 0)])