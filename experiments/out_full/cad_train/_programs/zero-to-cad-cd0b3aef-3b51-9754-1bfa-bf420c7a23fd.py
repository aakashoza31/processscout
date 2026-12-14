import sand3d as s3d
import math
SHAFT_DIAMETER = 20.0
OVERALL_LENGTH = 80.0
SHOULDER_RADIUS = 10.0
SHOULDER_LENGTH = 15.0
CHAMFER_DISTANCE = 1.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 3.0
GROOVE_START = 30.0
GROOVE_END = 50.0

shaft_radius = SHAFT_DIAMETER / 2
shoulder_start = OVERALL_LENGTH - SHOULDER_LENGTH
groove_length = GROOVE_END - GROOVE_START
profile = s3d.poly([(0, 0), (shaft_radius, 0), (shaft_radius, shoulder_start), s3d.arc(through=(shaft_radius + 1.5 * SHOULDER_RADIUS, shoulder_start + SHOULDER_LENGTH / 2), to=(shaft_radius + 2 * SHOULDER_RADIUS, OVERALL_LENGTH)), (0, OVERALL_LENGTH)])
part = s3d.revolve("Part", profile)
s3d.chamfer(part, CHAMFER_DISTANCE, angle=math.degrees(0.1))
cutter = s3d.box("Groove cutter", GROOVE_WIDTH, GROOVE_DEPTH, groove_length)
cutter = s3d.at(cutter, x=-shaft_radius + GROOVE_DEPTH / 2, y=shaft_radius - GROOVE_DEPTH / 2, z=GROOVE_START)
s3d.cut(part, cutter)