import sand3d as s3d
import math
LEFT_RADIUS = 9.0
RIGHT_RADIUS = 45.5 - 28.21
HALF_WIDTH = 3.5
RIGHT_CENTER_X = 28.21
THICKNESS = 3.0
LEFT_ENDPOINT_X = 8.29
RIGHT_ENDPOINT_X = 28.21
left_a = math.degrees(math.atan2(HALF_WIDTH, LEFT_ENDPOINT_X))
right_a = math.degrees(math.asin(HALF_WIDTH / RIGHT_RADIUS))
shift = (RIGHT_CENTER_X + RIGHT_RADIUS - LEFT_RADIUS) / 2
profile = s3d.poly([
    s3d.arc(center=(-shift, 0), r=LEFT_RADIUS, start=left_a, end=360-left_a),
    (RIGHT_ENDPOINT_X-shift, HALF_WIDTH),
    (RIGHT_CENTER_X + RIGHT_RADIUS * math.cos(math.radians(right_a))-shift, HALF_WIDTH),
    s3d.arc(center=(RIGHT_CENTER_X-shift, 0), r=RIGHT_RADIUS, start=right_a, end=-right_a),
])
part = s3d.extrude("ParametricSolid", profile, THICKNESS)