import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
WALL_THICKNESS = 4.0
CUTOUT_LENGTH = 30.0
CUTOUT_WIDTH = 20.0
HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 10.0

arc_radius = math.sqrt(40.0)
base = s3d.extrude("Base", s3d.poly([(0, 0), (BASE_LENGTH, 0), (BASE_LENGTH, BASE_WIDTH - WALL_THICKNESS), s3d.arc(center=(BASE_LENGTH - 6, BASE_WIDTH - 6), r=arc_radius, start=math.degrees(math.atan2(2, 6)), end=math.degrees(math.atan2(6, -2))), (0, BASE_WIDTH)]), BASE_THICKNESS)
s3d.pocket(base, s3d.rect(CUTOUT_LENGTH, CUTOUT_WIDTH), depth=WALL_THICKNESS, on=base.face("top").move(x=BASE_LENGTH / 2 - WALL_THICKNESS, y=0))
s3d.hole(base, HOLE_DIAMETER, on=(BASE_LENGTH / 2, BASE_WIDTH / 2))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
s3d.transform(base, x=-BASE_LENGTH / 2, y=-BASE_WIDTH / 2)