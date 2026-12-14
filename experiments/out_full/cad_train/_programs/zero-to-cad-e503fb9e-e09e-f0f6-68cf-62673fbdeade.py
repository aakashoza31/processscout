import sand3d as s3d
import math
BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_HEIGHT = 8.0
FRAME_MARGIN = 5.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
CSK_DIAMETER = 8.0
CSK_ANGLE = 82.0
HOLE_DEPTH = BASE_THICKNESS + FRAME_HEIGHT
CSK_DEPTH = (CSK_DIAMETER / 2 - HOLE_DIAMETER / 2) / math.tan(math.radians(CSK_ANGLE / 2))
part = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS + FRAME_HEIGHT)
part = s3d.at(part, z=0)
cavity = s3d.extrude("Cavity", s3d.rect(BASE_LENGTH - 2 * FRAME_MARGIN, BASE_WIDTH - 2 * FRAME_MARGIN, chamfer=CHAMFER_SIZE), FRAME_HEIGHT + 1)
cavity = s3d.at(cavity, z=BASE_THICKNESS)
s3d.cut(part, cavity)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, csk=(CSK_DIAMETER, CSK_ANGLE), on=[s3d.Frame((0, BASE_WIDTH / 2, 0)), s3d.Frame((0, -BASE_WIDTH / 2, 0)), s3d.Frame((BASE_LENGTH / 2, 0, 0)), s3d.Frame((-BASE_LENGTH / 2, 0, 0))])