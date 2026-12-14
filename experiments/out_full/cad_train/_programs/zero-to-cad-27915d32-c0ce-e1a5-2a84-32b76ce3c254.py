import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
OCTAGON_OUTER_RADIUS = 30.0
FRAME_THICKNESS = 4.0
FRAME_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.5
TRI_SIDE = 40.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
outer = s3d.polygon(8, OCTAGON_OUTER_RADIUS)
inner = s3d.polygon(8, OCTAGON_OUTER_RADIUS - FRAME_THICKNESS)
frame = s3d.extrude("Frame", outer, FRAME_HEIGHT, on=base.face("top"))
opening = s3d.extrude("Frame opening", inner, FRAME_HEIGHT, on=base.face("top"))
s3d.cut(frame, opening)
s3d.join(base, frame)
hole_radius = TRI_SIDE / math.sqrt(3)
s3d.hole(base, HOLE_DIAMETER, on=[(0, hole_radius), (-TRI_SIDE / 2, -hole_radius / 2), (TRI_SIDE / 2, -hole_radius / 2)])