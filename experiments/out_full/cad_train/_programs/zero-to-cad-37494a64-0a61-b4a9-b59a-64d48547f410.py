import sand3d as s3d

LEG_HEIGHT = 80.0
LEG_WIDTH = 60.0
THICKNESS = 10.0
HOLE_DIAMETER = 8.0
HOLE1_Y = LEG_HEIGHT * 0.3
HOLE2_Y = LEG_HEIGHT * 0.7
CHAMFER_SIZE = 3.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 20.0

bracket = s3d.extrude("LBracket", s3d.poly([
    (-LEG_WIDTH / 2, -LEG_HEIGHT / 2),
    (-LEG_WIDTH / 2, LEG_HEIGHT / 2),
    (-LEG_WIDTH / 2 + THICKNESS, LEG_HEIGHT / 2),
    (LEG_WIDTH / 2 - CHAMFER_SIZE, LEG_HEIGHT / 2),
    (LEG_WIDTH / 2, LEG_HEIGHT / 2 - CHAMFER_SIZE),
    (LEG_WIDTH / 2, LEG_HEIGHT / 2 - THICKNESS),
    (LEG_WIDTH / 2 - THICKNESS, LEG_HEIGHT / 2 - THICKNESS),
    (LEG_WIDTH / 2 - THICKNESS, -LEG_HEIGHT / 2),
]), THICKNESS)

s3d.pocket(bracket, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS,
           on=s3d.Frame((0, LEG_HEIGHT / 2 - THICKNESS / 2, THICKNESS)))
s3d.hole(bracket, HOLE_DIAMETER, depth=THICKNESS,
         on=[s3d.Frame((-LEG_WIDTH / 2 + THICKNESS / 2, -LEG_HEIGHT / 2 + HOLE1_Y, THICKNESS / 2), normal=(1, 0, 0)),
             s3d.Frame((-LEG_WIDTH / 2 + THICKNESS / 2, -LEG_HEIGHT / 2 + HOLE2_Y, THICKNESS / 2), normal=(1, 0, 0))])