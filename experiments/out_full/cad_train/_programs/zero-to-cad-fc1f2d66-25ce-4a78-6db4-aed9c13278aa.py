import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_SIDE = 40.0
FRAME_HEIGHT = 12.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 8.0
HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
frame = s3d.extrude("triangular frame", s3d.polygon(3, 2 * FRAME_SIDE / math.sqrt(3)), FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_THICKNESS, rz=90)
s3d.join(base, frame)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=s3d.Frame((0, 0, BASE_THICKNESS + FRAME_HEIGHT)))
s3d.hole(base, HOLE_DIAMETER, on=[(-20.0, 0.0), (20.0, 0.0), (0.0, 15.0)])