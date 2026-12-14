import sand3d as s3d
import math

BASE_RADIUS = 20.0
OUTER_RADIUS = 35.0
CAM_HEIGHT = 40.0
ARC_CTRL_X = 30.0
ARC_CTRL_Y = 20.0
CENTRAL_BORE_DIA = 10.0
MOUNT_HOLE_DIA = 5.0
MOUNT_OFFSET = 25.0
CHAMFER_SIZE = 0.8

arc_center_x = -2.5
arc_center_y = 52.5
arc_radius = math.hypot(BASE_RADIUS - arc_center_x, CAM_HEIGHT / 2 - arc_center_y)
section = s3d.poly([(CENTRAL_BORE_DIA / 2 + CHAMFER_SIZE, 0), (BASE_RADIUS, 0), (BASE_RADIUS, CAM_HEIGHT / 2), s3d.arc(center=(arc_center_x, arc_center_y), r=arc_radius, start=-55.305, end=-18.435), (CENTRAL_BORE_DIA / 2, CAM_HEIGHT), (CENTRAL_BORE_DIA / 2, CHAMFER_SIZE)])
cam = s3d.revolve("Cam", section)
s3d.hole(cam, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, 2 * MOUNT_OFFSET).move(y=CAM_HEIGHT / 2))