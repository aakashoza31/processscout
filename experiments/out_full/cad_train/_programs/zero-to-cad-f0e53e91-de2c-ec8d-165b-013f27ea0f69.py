import sand3d as s3d
import math
BASE_OUTER_RADIUS = 40.0
BASE_INNER_RADIUS = 30.0
BASE_HEIGHT = 20.0
FRAME_MAJOR_AXIS = 35.0
FRAME_MINOR_AXIS = 20.0
FRAME_HEIGHT = 5.0
SCREW_HOLE_DIAMETER = 4.0
SCREW_SPACING = 15.0
CHAMFER_SIZE = 0.8
base = s3d.extrude("annular base", s3d.circle(BASE_OUTER_RADIUS * 2), BASE_HEIGHT)
s3d.hole(base, BASE_INNER_RADIUS * 2)
frame = s3d.extrude("elliptical plate", s3d.ellipse(FRAME_MAJOR_AXIS * 2, FRAME_MINOR_AXIS * 2), FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_HEIGHT)
s3d.join(base, frame)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.grid(3, 1, SCREW_SPACING).move(z=BASE_HEIGHT))
s3d.chamfer(base, CHAMFER_SIZE, angle=math.degrees(0.5))