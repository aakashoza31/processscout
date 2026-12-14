import sand3d as s3d

LEG_LENGTH = 80.0
LEG_THICKNESS = 20.0
WALL_THICKNESS = 1.5
EXTRUDE_DEPTH = 40.0
CHAMFER_SIZE = 0.5
COUNTERSINK_HOLE_DIAMETER = 5.0
COUNTERSINK_COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_DEPTH = 2.0
HOLE_SPACING = 20.0
HOLES_PER_LEG = 3

OUTER_WIDTH = LEG_THICKNESS + LEG_THICKNESS
OUTER_HEIGHT = LEG_LENGTH + LEG_THICKNESS
INNER_DEPTH = EXTRUDE_DEPTH - 2 * WALL_THICKNESS
HOLE_CLEARANCE = WALL_THICKNESS
COUNTERBORE_DEPTH = COUNTERSINK_DEPTH + HOLE_CLEARANCE

outer_profile = s3d.poly([(-20.0, -50.0), (0.0, -50.0), (0.0, 30.0), (20.0, 30.0), (20.0, 50.0), (-20.0, 50.0)])
inner_profile = s3d.poly([(-18.5, -48.5), (-1.5, -48.5), (-1.5, 28.5), (18.5, 28.5), (18.5, 48.5), (-18.5, 48.5)])
bracket = s3d.extrude("LBracket", outer_profile, EXTRUDE_DEPTH)
s3d.chamfer(bracket, CHAMFER_SIZE, angle=1.0)
cavity = s3d.extrude("Cavity", inner_profile, INNER_DEPTH, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(bracket, cavity)
# The hole locations are expressed in world coordinates on the two outward-facing walls.
vertical_frames = [s3d.Frame((20.0, 0.0, 0.0), normal=(1, 0, 0)), s3d.Frame((20.0, 0.0, 20.0), normal=(1, 0, 0)), s3d.Frame((20.0, 0.0, 40.0), normal=(1, 0, 0))]
horizontal_frames = [s3d.Frame((-20.0, 50.0, 20.0), normal=(0, 1, 0)), s3d.Frame((0.0, 50.0, 20.0), normal=(0, 1, 0)), s3d.Frame((20.0, 50.0, 20.0), normal=(0, 1, 0))]
s3d.hole(bracket, COUNTERSINK_HOLE_DIAMETER, on=vertical_frames, depth=3.0, cbore=(COUNTERSINK_COUNTERSINK_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(bracket, COUNTERSINK_HOLE_DIAMETER, on=horizontal_frames, depth=3.0, cbore=(COUNTERSINK_COUNTERSINK_DIAMETER, COUNTERBORE_DEPTH))