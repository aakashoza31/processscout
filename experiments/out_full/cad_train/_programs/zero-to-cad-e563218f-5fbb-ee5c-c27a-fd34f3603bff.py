import sand3d as s3d

LEG_HEIGHT = 70
LEG_THICKNESS = 10
FOOT_LENGTH = 40
FOOT_THICKNESS = 8
BASE_RADIUS = 15
CHAMFER = 1.0
HOLE_DIAMETER = 5
HOLE_SPACING = 15
HOLE_OFFSET = 10

outer_leg_radius = BASE_RADIUS + LEG_THICKNESS
outer_foot_radius = outer_leg_radius + FOOT_LENGTH
x_center = BASE_RADIUS + LEG_THICKNESS / 2

bracket = s3d.revolve("LBracketRevolve", [(BASE_RADIUS, 0), (BASE_RADIUS, LEG_HEIGHT), (outer_leg_radius, LEG_HEIGHT), (outer_leg_radius, LEG_THICKNESS), (outer_foot_radius, LEG_THICKNESS), (outer_foot_radius, 0)])
s3d.chamfer(bracket, CHAMFER, angle=1)
hole_frames = [s3d.Frame((0, x_center, HOLE_OFFSET), normal=(1, 0, 0)), s3d.Frame((0, x_center, HOLE_OFFSET + HOLE_SPACING), normal=(1, 0, 0)), s3d.Frame((0, x_center, HOLE_OFFSET + 2 * HOLE_SPACING), normal=(1, 0, 0))]
s3d.hole(bracket, HOLE_DIAMETER, on=hole_frames)