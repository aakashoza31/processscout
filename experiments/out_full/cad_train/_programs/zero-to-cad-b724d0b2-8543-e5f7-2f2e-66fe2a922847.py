import sand3d as s3d

LEG1_LENGTH = 80.0
LEG2_LENGTH = 60.0
THICKNESS = 10.0
WIDTH = 30.0
RIB_LENGTH = 20.0
RIB_THICKNESS = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
CHAMFER = 1.0

profile = s3d.poly([(-15, -45), (-5, -45), (-5, 35), (15, 35), (15, 40), (-5, 40), (-5, 45), (-15, 45)])
bracket = s3d.extrude("LBracket", profile, WIDTH)
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(3, 3, HOLE_SPACING, HOLE_SPACING).move(x=-8.5, y=3.75))
s3d.chamfer(bracket, CHAMFER)