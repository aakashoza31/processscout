import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 5.0
EXTRUDE_LENGTH = 30.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 25.0
HOLES_PER_LEG = 2
HOLE_OFFSET = THICKNESS + 5.0

profile = s3d.poly([(-LEG_WIDTH / 2, -LEG_LENGTH / 2), (LEG_WIDTH / 2, -LEG_LENGTH / 2), (LEG_WIDTH / 2, LEG_LENGTH / 2), (LEG_WIDTH / 2 - THICKNESS, LEG_LENGTH / 2), (LEG_WIDTH / 2 - THICKNESS, -LEG_LENGTH / 2 + THICKNESS), (-LEG_WIDTH / 2, -LEG_LENGTH / 2 + THICKNESS)])
bracket = s3d.extrude("L bracket", profile, EXTRUDE_LENGTH)
s3d.fillet(bracket, FILLET_RADIUS, edges="side")
s3d.hole(bracket, HOLE_DIAMETER, on=[s3d.Frame((0, -LEG_LENGTH / 2 + THICKNESS / 2, 12.5), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((0, -LEG_LENGTH / 2 + THICKNESS / 2, 37.5), normal=(0, 1, 0), up=(0, 0, 1))])
s3d.hole(bracket, HOLE_DIAMETER, on=[s3d.Frame((-LEG_WIDTH / 2 + THICKNESS / 2, -2.5 - LEG_LENGTH / 2, EXTRUDE_LENGTH / 2), normal=(1, 0, 0)), s3d.Frame((-LEG_WIDTH / 2 + THICKNESS / 2, 22.5 - LEG_LENGTH / 2, EXTRUDE_LENGTH / 2), normal=(1, 0, 0))])