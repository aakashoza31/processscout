import sand3d as s3d
import math

STUB_LENGTH = 60.0
BASE_WIDTH = 30.0
BASE_HEIGHT = 20.0
ARC_RADIUS = 10.0
POCKET_WIDTH = 15.0
POCKET_HEIGHT = 5.0
POCKET_DEPTH = 10.0
CHAMFER_DISTANCE = 2.0

arc_center_x = BASE_WIDTH / 2
arc_start_y = BASE_HEIGHT - ARC_RADIUS
arc_control_y = BASE_HEIGHT + ARC_RADIUS
arc_center_y = (arc_control_y**2 - arc_start_y**2 - arc_center_x**2) / (2 * (arc_control_y - arc_start_y))
arc_radius_actual = math.sqrt(arc_center_x**2 + (arc_start_y - arc_center_y)**2)
arc_start_angle = math.degrees(math.atan2(arc_start_y - arc_center_y, BASE_WIDTH - arc_center_x))
arc_end_angle = 180 - arc_start_angle
profile = s3d.poly([(-BASE_WIDTH/2, -BASE_HEIGHT/2), (BASE_WIDTH/2, -BASE_HEIGHT/2), (BASE_WIDTH/2, arc_start_y-BASE_HEIGHT/2), s3d.arc(center=(0, arc_center_y-BASE_HEIGHT/2), r=arc_radius_actual, start=arc_start_angle, end=arc_end_angle)])
stub = s3d.extrude("parametric_stub", profile, STUB_LENGTH)
s3d.chamfer(stub, CHAMFER_DISTANCE, edges="top")
s3d.pocket(stub, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=stub.face("bottom").move(y=-5))