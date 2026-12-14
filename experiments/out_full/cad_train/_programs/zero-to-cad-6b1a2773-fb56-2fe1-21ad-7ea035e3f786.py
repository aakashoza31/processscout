import sand3d as s3d
import math

GEAR_RADIUS = 20.0
TOOTH_HEIGHT = 8.0
TOOTH_ANGLE = 20.0
MOTOR_WIDTH = 70.0
MOTOR_HEIGHT = 40.0
LOFT_HEIGHT = 50.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0
MOUNT_HOLE_ROWS = 2
MOUNT_HOLE_COLS = 2

half_angle = math.radians(TOOTH_ANGLE / 2)
bottom = s3d.poly([(GEAR_RADIUS * math.cos(-half_angle), GEAR_RADIUS * math.sin(-half_angle)), ((GEAR_RADIUS + TOOTH_HEIGHT) * math.cos(-half_angle), (GEAR_RADIUS + TOOTH_HEIGHT) * math.sin(-half_angle)), ((GEAR_RADIUS + TOOTH_HEIGHT) * math.cos(half_angle), (GEAR_RADIUS + TOOTH_HEIGHT) * math.sin(half_angle)), (GEAR_RADIUS * math.cos(half_angle), GEAR_RADIUS * math.sin(half_angle))])
body = s3d.loft("Lofted solid", s3d.at(bottom, z=0), s3d.at(s3d.rect(MOTOR_WIDTH, MOTOR_HEIGHT), z=LOFT_HEIGHT))
s3d.chamfer(body, FILLET_RADIUS, edges="end")
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(MOUNT_HOLE_COLS, MOUNT_HOLE_ROWS, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))