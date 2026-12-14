import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_WIDTH = 20.0
FRAME_HEIGHT = 8.0
CHAMFER_DISTANCE = 0.5
HOLE_RADIUS = 2.0
HOLE_DX = 30.0
HOLE_DY = 20.0

base = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
vertical_bar = s3d.at(s3d.box("VerticalBar", FRAME_WIDTH, BASE_LENGTH, FRAME_HEIGHT), z=BASE_THICKNESS)
horizontal_bar = s3d.at(s3d.box("HorizontalBar", BASE_LENGTH, FRAME_WIDTH, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, vertical_bar, horizontal_bar)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
s3d.hole(base, HOLE_RADIUS * 2, on=[(HOLE_DX, HOLE_DY), (HOLE_DX, -HOLE_DY), (-HOLE_DX, HOLE_DY), (-HOLE_DX, -HOLE_DY), (HOLE_DY, HOLE_DX), (HOLE_DY, -HOLE_DX), (-HOLE_DY, HOLE_DX), (-HOLE_DY, -HOLE_DX)])