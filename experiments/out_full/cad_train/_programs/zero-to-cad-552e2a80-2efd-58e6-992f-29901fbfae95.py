import sand3d as s3d

LEG_THICKNESS = 8.0
LONG_LEG_LENGTH = 70.0
SHORT_LEG_LENGTH = 45.0
BRACKET_DEPTH = 20.0
GUSSET_SIZE = 12.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_LONG = 30.0
HOLE_SPACING_SHORT = 30.0

bracket = s3d.extrude("Bracket", s3d.poly([(-26.5, -35.0), (-26.5, 35.0), (-18.5, 35.0), (-18.5, 27.0), (26.5, 27.0), (26.5, -35.0)]), BRACKET_DEPTH)
s3d.chamfer(bracket, CHAMFER_SIZE, angle=30)
s3d.hole(bracket, HOLE_DIAMETER, on=[(-22.5, -14.0), (-22.5, 16.0), (-11.0, -31.0), (19.0, -31.0)])
gusset = s3d.extrude("Gusset", s3d.poly([(-18.5, -27.0), (-6.5, -27.0), (-18.5, -15.0)]), BRACKET_DEPTH)
s3d.chamfer(gusset, CHAMFER_SIZE, angle=30)