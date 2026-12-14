import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_LENGTH = 60.0
BASE_THICKNESS = 5.0
BEARING_DIAMETER = 30.0
BEARING_DEPTH = 8.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 4.0
HOLE_DIAMETER = 6.0
HOLE_CIRCLE_RADIUS = 25.0
MOUNTING_HOLE_COUNT = 6
CHAMFER_SIZE = 1.0

base = s3d.box("Base", OVERALL_WIDTH, OVERALL_LENGTH, BASE_THICKNESS)
s3d.hole(base, BEARING_DIAMETER, depth=BEARING_DEPTH, on=s3d.Frame((0, 0, BASE_THICKNESS)).turn(rx=180))
width_rib = s3d.at(s3d.box("Width rib", OVERALL_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=-BASE_THICKNESS)
length_rib = s3d.at(s3d.box("Length rib", RIB_THICKNESS, OVERALL_LENGTH, RIB_HEIGHT), z=-BASE_THICKNESS)
right_rib = s3d.at(s3d.box("Right reinforcement rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=OVERALL_WIDTH / 4, z=-BASE_THICKNESS)
left_rib = s3d.at(s3d.box("Left reinforcement rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=-OVERALL_WIDTH / 4, z=-BASE_THICKNESS)
s3d.join(base, width_rib, length_rib, right_rib, left_rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(MOUNTING_HOLE_COUNT, HOLE_CIRCLE_RADIUS), depth=BASE_THICKNESS + BASE_THICKNESS + RIB_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")