import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
THICKNESS = 5.0
INNER_FILLET = 2.0
GUSSET_HEIGHT = 25.0
GUSSET_THICKNESS = 5.0
TAP_HOLE_DIA = 6.0
TAP_CLEARANCE = 7.0
TAP_DEPTH = 5.0
CHAMFER_DIM = 0.5

base = s3d.extrude("Bracket", s3d.poly([
    (-LEG_WIDTH / 2, -LEG_LENGTH / 2), (LEG_WIDTH / 2, -LEG_LENGTH / 2),
    (LEG_WIDTH / 2, LEG_LENGTH / 2 - LEG_WIDTH),
    s3d.arc(through=(LEG_WIDTH / 2 + INNER_FILLET, LEG_LENGTH / 2 - LEG_WIDTH + INNER_FILLET), to=(LEG_WIDTH / 2, LEG_LENGTH / 2)),
    (-LEG_WIDTH / 2, LEG_LENGTH / 2)
]), THICKNESS)
gusset = s3d.extrude("Side gusset", s3d.poly([
    (-(LEG_LENGTH - GUSSET_HEIGHT) / 2, THICKNESS / 2),
    (0, THICKNESS / 2 + GUSSET_THICKNESS),
    (GUSSET_HEIGHT, THICKNESS / 2)
]), GUSSET_THICKNESS, on=s3d.Frame((-LEG_WIDTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
base = s3d.join(base, gusset)
s3d.hole(base, TAP_CLEARANCE + 2.0, on=[(0, -LEG_LENGTH / 2 + LEG_WIDTH / 2), (0, LEG_LENGTH / 2 - LEG_WIDTH / 2)])
s3d.chamfer(base, CHAMFER_DIM, edges="side")