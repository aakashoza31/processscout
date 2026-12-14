import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_LENGTH = 60.0
BASE_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_DEPTH = 2.0
RIB_SPACING = 12.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 5.0
HOLE_MARGIN = 10.0
CAVITY_MARGIN = 5.0
CAVITY_DEPTH = 3.0

base = s3d.box("tray", OVERALL_WIDTH, OVERALL_LENGTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
ribs_top = s3d.at(s3d.copy(rib), on=s3d.grid(5, 1, RIB_SPACING).move(x=-4, y=OVERALL_LENGTH / 2 - RIB_DEPTH / 2), z=BASE_THICKNESS)
ribs_bottom = s3d.at(s3d.copy(rib), on=s3d.grid(5, 1, RIB_SPACING).move(x=-4, y=-OVERALL_LENGTH / 2 + RIB_DEPTH / 2), z=BASE_THICKNESS)
s3d.delete(rib)
rib_vertical = s3d.box("vertical rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT)
ribs_right = s3d.at(s3d.copy(rib_vertical), on=s3d.grid(1, 4, 0, RIB_SPACING).move(x=OVERALL_WIDTH / 2 - RIB_DEPTH / 2), z=BASE_THICKNESS)
ribs_left = s3d.at(rib_vertical, on=s3d.grid(1, 4, 0, RIB_SPACING).move(x=-OVERALL_WIDTH / 2 + RIB_DEPTH / 2), z=BASE_THICKNESS)
s3d.join(base, ribs_top, ribs_bottom, ribs_right, ribs_left)

cavity = s3d.box("cavity cutter", OVERALL_WIDTH - 2 * CAVITY_MARGIN, OVERALL_LENGTH - 2 * CAVITY_MARGIN, BASE_THICKNESS + CAVITY_DEPTH + RIB_HEIGHT)
cavity = s3d.at(cavity, z=CAVITY_DEPTH - BASE_THICKNESS / 2 + CHAMFER_DISTANCE)
s3d.cut(base, cavity)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_DISTANCE, on=[(-OVERALL_WIDTH / 2 + HOLE_MARGIN, 0), (OVERALL_WIDTH / 2 - HOLE_MARGIN, 0), (0, -OVERALL_LENGTH / 2 + HOLE_MARGIN), (0, OVERALL_LENGTH / 2 - HOLE_MARGIN)])