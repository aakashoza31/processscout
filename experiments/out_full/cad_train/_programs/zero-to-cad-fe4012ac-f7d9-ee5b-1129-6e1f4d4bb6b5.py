import sand3d as s3d
LEG_LENGTH_LONG = 80.0
LEG_WIDTH = 30.0
THICKNESS = 8.0
EXTRUDE_DEPTH = 20.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 5.4
HOLE_SPACING = 15.0
HOLE_COUNT = 4
HOLE_DEPTH = 8.0

profile = s3d.poly([(-LEG_LENGTH_LONG / 2, -LEG_WIDTH / 2), (LEG_LENGTH_LONG / 2, -LEG_WIDTH / 2), (LEG_LENGTH_LONG / 2, -LEG_WIDTH / 2 + THICKNESS), (-LEG_LENGTH_LONG / 2 + LEG_WIDTH, -LEG_WIDTH / 2 + THICKNESS), (-LEG_LENGTH_LONG / 2 + LEG_WIDTH, LEG_WIDTH / 2 + THICKNESS), (-LEG_LENGTH_LONG / 2, LEG_WIDTH / 2 + THICKNESS)])
part = s3d.extrude("L_profile", profile, EXTRUDE_DEPTH)
s3d.chamfer(part, CHAMFER_SIZE, edges="all")
hole_frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=s3d.Frame(origin=(-22.5, -LEG_WIDTH / 2, THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH + 2 * CHAMFER_SIZE, on=hole_frames)