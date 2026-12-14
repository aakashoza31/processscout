import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 4.0
FRAME_MARGIN = 5.0
FRAME_BAR_WIDTH = 8.0
FRAME_HEIGHT = 6.0
PILOT_DIA = 3.0
CSK_DIAMETER = 4.0
CSK_ANGLE = 82.0
CSK_DEPTH = 6.0
CHAMFER_DIST = 0.5

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
horizontal_bar = s3d.at(s3d.box("horizontal_bar", BASE_LENGTH - 2 * FRAME_MARGIN, FRAME_BAR_WIDTH, FRAME_HEIGHT), z=BASE_THICKNESS - FRAME_HEIGHT / 2 + BASE_THICKNESS / 2)
vertical_bar = s3d.at(s3d.box("vertical_bar", FRAME_BAR_WIDTH, BASE_WIDTH - 2 * FRAME_MARGIN, FRAME_HEIGHT), z=BASE_THICKNESS - FRAME_HEIGHT / 2 + BASE_THICKNESS / 2)
s3d.join(base, horizontal_bar, vertical_bar)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
s3d.hole(base, PILOT_DIA, depth=CSK_DEPTH, csk=(CSK_DIAMETER, CSK_ANGLE), on=s3d.grid(5, 4, 12, 8))