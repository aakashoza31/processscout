import sand3d as s3d

BASE_DIAMETER = 40.0
BASE_THICKNESS = 8.0
SHAFT_DIAMETER = 20.0
SHAFT_LENGTH = 30.0
HEAD_RADIUS = 30.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 5.0
DETENT_WIDTH = 8.0
DETENT_DEPTH = 2.0
DETENT_ANGLE = 45.0
CHAMFER_SIZE = 0.5

body = s3d.revolve("KnobBody", [(10, 0), (10, 30), (30, 30), s3d.arc(center=(0, 45), r=30, start=-30, end=30), (0, 60), (0, 0)])
base = s3d.cylinder("BaseDisc", BASE_DIAMETER, BASE_THICKNESS)
s3d.join(body, base)
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")