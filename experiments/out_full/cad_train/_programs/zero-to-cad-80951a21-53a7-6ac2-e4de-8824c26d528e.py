import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 12.0
FRAME_WALL = 4.0
HOLE_DIAMETER = 3.0
HOLE_COUNT = 10
HOLE_MARGIN = 10.0
CHAMFER_DISTANCE = 0.5

inner_length = BASE_LENGTH - 2 * FRAME_WALL
inner_width = BASE_WIDTH - 2 * FRAME_WALL
hole_spacing = (inner_length - 2 * HOLE_MARGIN) / (HOLE_COUNT - 1)
frame_top = BASE_THICKNESS + FRAME_HEIGHT
outer = s3d.poly([(-BASE_LENGTH / 2 + CHAMFER_DISTANCE, -BASE_WIDTH / 2), (BASE_LENGTH / 2 - CHAMFER_DISTANCE, -BASE_WIDTH / 2), (BASE_LENGTH / 2, -BASE_WIDTH / 2 + CHAMFER_DISTANCE), (BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_DISTANCE), (BASE_LENGTH / 2 - CHAMFER_DISTANCE, BASE_WIDTH / 2), (-BASE_LENGTH / 2 + CHAMFER_DISTANCE, BASE_WIDTH / 2), (-BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_DISTANCE), (-BASE_LENGTH / 2, -BASE_WIDTH / 2 + CHAMFER_DISTANCE)])
tray = s3d.extrude("Tray", outer, frame_top)
inner = s3d.poly([(-inner_length / 2 + CHAMFER_DISTANCE, -inner_width / 2), (inner_length / 2 - CHAMFER_DISTANCE, -inner_width / 2), (inner_length / 2, -inner_width / 2 + CHAMFER_DISTANCE), (inner_length / 2, inner_width / 2 - CHAMFER_DISTANCE), (inner_length / 2 - CHAMFER_DISTANCE, inner_width / 2), (-inner_length / 2 + CHAMFER_DISTANCE, inner_width / 2), (-inner_length / 2, inner_width / 2 - CHAMFER_DISTANCE), (-inner_length / 2, -inner_width / 2 + CHAMFER_DISTANCE)])
cavity = s3d.at(s3d.extrude("Interior", inner, frame_top), z=BASE_THICKNESS)
s3d.cut(tray, cavity)
s3d.hole(tray, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, hole_spacing).move(x=-(inner_length / 2 - HOLE_MARGIN)))