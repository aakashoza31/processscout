import sand3d as s3d

LEG_X = 50.0
LEG_Y = 30.0
THICKNESS = 5.0
GUSSET_THICKNESS = 3.0
GUSSET_LEG = 15.0
HOLE_DIAMETER = 7.0
HOLE_OFFSET = 4.0
CHAMFER_SIZE = 1.0

bracket = s3d.extrude("LBracketSolid", s3d.poly([
    (-25.0, -15.0), (25.0, -15.0), (25.0, -10.0),
    (-20.0, -10.0), (-20.0, 15.0), (-25.0, 15.0),
], chamfer=CHAMFER_SIZE), THICKNESS)
s3d.hole(bracket, HOLE_DIAMETER, on=(-25.0 + HOLE_OFFSET, -15.0 + HOLE_OFFSET))
gusset = s3d.extrude("Gusset", s3d.poly([
    (-25.0, -10.0), (-25.0 + GUSSET_LEG, -10.0),
    (-20.0, -15.0 + GUSSET_LEG),
]), GUSSET_THICKNESS)
s3d.join(bracket, gusset)