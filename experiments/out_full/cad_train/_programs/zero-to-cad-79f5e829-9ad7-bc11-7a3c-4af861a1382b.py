import sand3d as s3d

LEG_HEIGHT = 70.0
LEG_LENGTH = 50.0
LEG_WIDTH = 20.0
THICKNESS = 8.0
GUSSET_THICKNESS = 5.0
HOLE_DIAMETER = 6.0
HOLE_CLEARANCE = 6.5
CBORE_DIAMETER = 8.5
CBORE_DEPTH = 3.0
CHAMFER_SIZE = 2.0

vertical = s3d.extrude("VerticalLeg", s3d.rect(THICKNESS, LEG_WIDTH), LEG_HEIGHT)
horizontal = s3d.extrude("HorizontalLeg", s3d.poly([
    (-THICKNESS / 2, -LEG_LENGTH / 2),
    (THICKNESS / 2, -LEG_LENGTH / 2),
    (THICKNESS / 2, LEG_LENGTH / 2 - CHAMFER_SIZE),
    (THICKNESS / 2 - CHAMFER_SIZE, LEG_LENGTH / 2),
    (-THICKNESS / 2 + CHAMFER_SIZE, LEG_LENGTH / 2),
    (-THICKNESS / 2, LEG_LENGTH / 2 - CHAMFER_SIZE),
]), LEG_WIDTH)
horizontal = s3d.at(horizontal, y=LEG_WIDTH / 2, z=LEG_HEIGHT - THICKNESS)
gusset = s3d.extrude("Gusset", s3d.poly([
    (-THICKNESS / 2, 0),
    (-THICKNESS / 2 - GUSSET_THICKNESS, -GUSSET_THICKNESS),
    (0, -GUSSET_THICKNESS),
]), THICKNESS)
gusset = s3d.at(gusset, y=LEG_WIDTH / 2, z=LEG_HEIGHT - THICKNESS)
s3d.join(vertical, horizontal, gusset)
s3d.hole(vertical, HOLE_CLEARANCE, on=(0, LEG_WIDTH / 2 - LEG_WIDTH / 4), cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.at(vertical, z=0)