import sand3d as s3d

LEG1 = 60.0
LEG2 = 40.0
THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 8.0
CBORE_DIA = 10.0
CBORE_DEPTH = 6.0
MAIN_HOLE_DIA = 6.0
CHAMFER = 1.5

POST_HEIGHT = LEG1 - THICKNESS
base = s3d.cylinder("Revolved bracket", 2 * LEG2, THICKNESS)
post = s3d.at(s3d.cylinder("Central upright", 2 * THICKNESS, POST_HEIGHT), z=THICKNESS)
s3d.hole(base, MAIN_HOLE_DIA, on=(LEG1 / 2, 0), cbore=(CBORE_DIA, CBORE_DEPTH))
s3d.chamfer(base, CHAMFER, angle=30)
s3d.chamfer(post, CHAMFER, angle=30)