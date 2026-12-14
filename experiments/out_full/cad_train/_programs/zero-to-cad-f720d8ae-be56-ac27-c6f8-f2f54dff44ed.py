import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
EDGE_FILLET = 1.5
FRAME_HEIGHT = 5.0
FRAME_THICKNESS = 3.0
TRIANGLE_OUTER_SIDE = 60.0
HOLE_DIAMETER = 5.0
HOLE_RADIUS = 30.0
HOLE_COUNT = 9
CHAMFER_DISTANCE = 0.5

triangle_inner_side = TRIANGLE_OUTER_SIDE - 2 * FRAME_THICKNESS * math.sqrt(3)
base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET), BASE_THICKNESS)
frame = s3d.extrude("Triangular frame", s3d.polygon(3, TRIANGLE_OUTER_SIDE), FRAME_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)).turn(rz=90))
s3d.pocket(frame, s3d.polygon(3, triangle_inner_side), depth=FRAME_HEIGHT, on=frame.face("top"))
s3d.chamfer(frame, CHAMFER_DISTANCE, edges="top")
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS), depth=BASE_THICKNESS + FRAME_HEIGHT)