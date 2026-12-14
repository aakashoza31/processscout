import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_DEPTH = 40.0
BASE_THICKNESS = 8.0
SIDE_THICKNESS = 6.0
BRACKET_HEIGHT = 30.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_HEIGHT = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 20.0
HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 1.0

base = s3d.box("Bracket", OVERALL_WIDTH, OVERALL_DEPTH, BASE_THICKNESS)
flange = s3d.at(s3d.box("Flange", SIDE_THICKNESS, OVERALL_DEPTH, BRACKET_HEIGHT), x=-(OVERALL_WIDTH - SIDE_THICKNESS) / 2, z=BASE_THICKNESS)
other_flange = s3d.at(s3d.copy(flange), x=(OVERALL_WIDTH - SIDE_THICKNESS) / 2)
s3d.join(base, flange, other_flange)
interior_width = OVERALL_WIDTH - 2 * SIDE_THICKNESS
rib_gap = (interior_width - 3 * RIB_WIDTH) / 4
rib_x = interior_width / 2 - rib_gap - RIB_WIDTH / 2
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, OVERALL_DEPTH, RIB_HEIGHT), on=[s3d.Frame((-rib_x, 0, BASE_THICKNESS)), s3d.Frame((0, 0, BASE_THICKNESS)), s3d.Frame((rib_x, 0, BASE_THICKNESS))])
s3d.join(base, ribs)
hole_z_low = BASE_THICKNESS + BRACKET_HEIGHT / 3
hole_z_high = BASE_THICKNESS + 2 * BRACKET_HEIGHT / 3
hole_y = SIDE_THICKNESS / 2
hole_frames = [s3d.Frame((-OVERALL_WIDTH / 2 + SIDE_THICKNESS / 2, hole_y, hole_z_low), normal=(1, 0, 0)), s3d.Frame((-OVERALL_WIDTH / 2 + SIDE_THICKNESS / 2, hole_y, hole_z_high), normal=(1, 0, 0)), s3d.Frame((OVERALL_WIDTH / 2 - SIDE_THICKNESS / 2, hole_y, hole_z_low), normal=(1, 0, 0)), s3d.Frame((OVERALL_WIDTH / 2 - SIDE_THICKNESS / 2, hole_y, hole_z_high), normal=(1, 0, 0))]
s3d.hole(base, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(base, CHAMFER_SIZE, angle=45)