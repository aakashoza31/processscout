import sand3d as s3d
LEG_THICKNESS = 10.0
LEG_HEIGHT = 60.0
BRACKET_LENGTH = 80.0
OFFSET_X = 5.0
OFFSET_Y = 5.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_HEIGHT = 15.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 20.0
CHAMFER_SIZE = 1.0
profile = s3d.poly([(-12.5, -32.5), (-2.5, -32.5), (-2.5, 17.5), (7.5, 17.5), (7.5, 27.5), (-12.5, 27.5)])
lower = s3d.at(profile, z=0)
upper = s3d.at(s3d.poly([(-7.5, -27.5), (2.5, -27.5), (2.5, 22.5), (12.5, 22.5), (12.5, 32.5), (-7.5, 32.5)]), z=BRACKET_LENGTH)
bracket = s3d.loft("Bracket", lower, upper)
pocket = s3d.at(s3d.box("Pocket", POCKET_HEIGHT + LEG_THICKNESS, POCKET_WIDTH, POCKET_DEPTH), x=-5, y=-12.5, z=20)
bracket = s3d.cut(bracket, pocket)
drill = s3d.at(s3d.cylinder("Drill", HOLE_DIAMETER, HOLE_DEPTH + LEG_THICKNESS), x=-7.5, y=-27.5, z=15, rx=90)
bracket = s3d.cut(bracket, drill)
s3d.chamfer(bracket, CHAMFER_SIZE, angle=1)