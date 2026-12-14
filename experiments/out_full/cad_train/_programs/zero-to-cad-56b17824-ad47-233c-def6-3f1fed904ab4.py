import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
FRONT_CURVE_RADIUS = 15.0
SIDE_WALL_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 15.0
HOLE_MARGIN = 10.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 12.0

outline = s3d.poly([
    (-BASE_LENGTH / 2, -BASE_WIDTH / 2),
    (BASE_LENGTH / 2, -BASE_WIDTH / 2),
    (BASE_LENGTH / 2, BASE_WIDTH / 2 - FRONT_CURVE_RADIUS),
    s3d.arc(center=(BASE_LENGTH / 2 - FRONT_CURVE_RADIUS, BASE_WIDTH / 2 - FRONT_CURVE_RADIUS), r=FRONT_CURVE_RADIUS, start=0, end=90),
    (-BASE_LENGTH / 2, BASE_WIDTH / 2),
])
base = s3d.extrude('parametric_part', outline, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges='side', angle=45)
rib_count_x = int((BASE_LENGTH - 2 * SIDE_WALL_THICKNESS) // (RIB_SPACING + RIB_WIDTH))
rib_count_y = int((BASE_WIDTH - 2 * SIDE_WALL_THICKNESS) // (RIB_SPACING + RIB_WIDTH))
rib_pitch = RIB_SPACING + RIB_WIDTH
ribs = s3d.at(s3d.box('rib', RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS, on=s3d.grid(rib_count_x, rib_count_y, rib_pitch, rib_pitch))
s3d.join(base, ribs)
hole_count_x = int((BASE_LENGTH - 2 * HOLE_MARGIN) // HOLE_SPACING_X) + 1
hole_count_y = int((BASE_WIDTH - 2 * HOLE_MARGIN) // HOLE_SPACING_Y) + 1
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(hole_count_x, hole_count_y, HOLE_SPACING_X, HOLE_SPACING_Y))