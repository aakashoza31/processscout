import sand3d as s3d
import math

DEPTH = 12.0
BACK_WIDTH = 80.0
BACK_HEIGHT = 60.0
FRONT_WIDTH = 70.0
FRONT_HEIGHT = 50.0
FRONT_ANGLE = -10.0
CHAMFER_ANGLE = 30.0
CLEARANCE_HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0

chamfer_dist = DEPTH * math.tan(math.radians(CHAMFER_ANGLE))
front_angle = math.radians(FRONT_ANGLE)
y_shift = -(DEPTH + 2 * (FRONT_HEIGHT / 2) * abs(math.sin(front_angle))) / 2
back = s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT, chamfer=chamfer_dist), on=s3d.Frame((0, y_shift, BACK_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
front_frame = s3d.Frame((0, DEPTH + y_shift, BACK_HEIGHT / 2), normal=(0, math.cos(front_angle), math.sin(front_angle)), up=(0, -math.sin(front_angle), math.cos(front_angle)))
front = s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT, chamfer=chamfer_dist), on=front_frame)
mount = s3d.loft("CoolantValveMount", back, front)
s3d.hole(mount, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(1, 2, 0, HOLE_SPACING, on=front_frame))