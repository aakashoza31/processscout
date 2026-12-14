import sand3d as s3d
import math

LINEAR_WIDTH = 60.0
DEPTH = 30.0
BASE_HEIGHT = 15.0
SHOULDER_HEIGHT = 25.0
SHOULDER_WIDTH = 40.0
SHOULDER_DEPTH = 15.0
SHOULDER_OFFSET_Y = 2.0
ARC_HEIGHT = 5.0
KEY_SLOT_WIDTH = 8.0
KEY_SLOT_LENGTH = 12.0
KEY_SLOT_CENTER_Y = 24.0
CHAMFER_DISTANCE = 0.5
VERTICAL_FILLET = 0.3

arc_center_y = -575.0 / 10.0
arc_radius = math.sqrt((LINEAR_WIDTH / 2) ** 2 + (DEPTH - arc_center_y) ** 2)
arc_start_angle = math.degrees(math.atan2(DEPTH - arc_center_y, -LINEAR_WIDTH / 2))
arc_end_angle = 90.0 + 360.0
outline = s3d.poly([(0, DEPTH), s3d.arc(center=(LINEAR_WIDTH / 2, arc_center_y), r=arc_radius, start=arc_start_angle, end=arc_end_angle), (LINEAR_WIDTH, 0), (0, 0)])
base = s3d.extrude("Base", outline, BASE_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
shoulder_center_y = SHOULDER_OFFSET_Y + SHOULDER_DEPTH / 2
shoulder = s3d.at(s3d.extrude("Shoulder", s3d.rect(SHOULDER_WIDTH, SHOULDER_DEPTH), SHOULDER_HEIGHT - BASE_HEIGHT), y=shoulder_center_y, z=BASE_HEIGHT)
s3d.join(base, shoulder)
slot_center_y = shoulder_center_y + KEY_SLOT_CENTER_Y
s3d.pocket(base, s3d.rect(KEY_SLOT_WIDTH, KEY_SLOT_LENGTH), depth=BASE_HEIGHT, on=base.face("top").move(y=slot_center_y))
s3d.fillet(base, VERTICAL_FILLET, edges="side")