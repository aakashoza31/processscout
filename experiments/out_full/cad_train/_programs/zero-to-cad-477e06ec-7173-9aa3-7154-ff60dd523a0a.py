import sand3d as s3d
import math

CAP_OUTER_DIAMETER = 80.0
CAP_UPPER_DIAMETER = 70.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
KNURL_HEIGHT = 6.0
KNURL_PITCH = 8.0
KNURL_DEPTH = 2.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 10.0
CHAMFER_SIZE = 0.8

side_length = math.sqrt(CAP_HEIGHT**2 + ((CAP_OUTER_DIAMETER - CAP_UPPER_DIAMETER) / 2)**2)
inner_bottom = CAP_OUTER_DIAMETER / 2 - ((CAP_OUTER_DIAMETER - CAP_UPPER_DIAMETER) / 2) * WALL_THICKNESS / CAP_HEIGHT - WALL_THICKNESS * side_length / CAP_HEIGHT
inner_top = CAP_OUTER_DIAMETER / 2 - ((CAP_OUTER_DIAMETER - CAP_UPPER_DIAMETER) / 2) * (CAP_HEIGHT - WALL_THICKNESS) / CAP_HEIGHT - WALL_THICKNESS * side_length / CAP_HEIGHT
cavity = s3d.at(s3d.extrude("Cavity", s3d.circle(2 * inner_bottom), CAP_HEIGHT, taper=math.degrees(math.atan((inner_bottom - inner_top) / CAP_HEIGHT))), z=WALL_THICKNESS)
cap = s3d.extrude("Cap", s3d.circle(CAP_OUTER_DIAMETER), CAP_HEIGHT, taper=math.degrees(math.atan((CAP_OUTER_DIAMETER - CAP_UPPER_DIAMETER) / (2 * CAP_HEIGHT))))
s3d.cut(cap, cavity)
s3d.hole(cap, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=cap.face("top"))
s3d.chamfer(cap, CHAMFER_SIZE, edges="top")