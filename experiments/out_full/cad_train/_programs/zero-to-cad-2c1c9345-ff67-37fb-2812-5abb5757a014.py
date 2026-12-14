import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_INNER_RADIUS = 30.0
FRAME_OUTER_RADIUS = 35.0
FRAME_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_DISTANCE = 0.5

plate = s3d.box("ParametricFramePlate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
outer = s3d.at(s3d.cylinder("outer frame", FRAME_OUTER_RADIUS * 2, FRAME_HEIGHT), z=BASE_THICKNESS - FRAME_HEIGHT / 2)
s3d.join(plate, outer)
inner = s3d.at(s3d.cylinder("frame opening tool", FRAME_INNER_RADIUS * 2, FRAME_HEIGHT), z=BASE_THICKNESS - FRAME_HEIGHT / 2)
s3d.cut(plate, inner)