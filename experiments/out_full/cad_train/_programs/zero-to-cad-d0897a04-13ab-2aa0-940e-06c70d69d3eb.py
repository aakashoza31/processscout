import sand3d as s3d
import math
OVERALL_DIA = 80
SHOULDER_DIA = 70
HUB_DIA = 30
SHOULDER_THICKNESS = 4
HUB_THICKNESS = 8
TOTAL_THICKNESS = SHOULDER_THICKNESS + HUB_THICKNESS
V_GROOVE_DEPTH = 3
V_GROOVE_ANGLE = 40
BOLT_HOLE_DIA = 6.5
BOLT_SPACING = 30
CHAMFER_DIST = 0.5
V_GROOVE_WIDTH = 2 * V_GROOVE_DEPTH * math.tan(math.radians(V_GROOVE_ANGLE / 2))
GROOVE_CUTTER_OVERRUN = CHAMFER_DIST

result = s3d.extrude("result", s3d.circle(SHOULDER_DIA), SHOULDER_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", HUB_DIA, HUB_THICKNESS), z=SHOULDER_THICKNESS)
s3d.join(result, hub)
groove_profile = s3d.poly([(-V_GROOVE_WIDTH / 2, 0), (V_GROOVE_WIDTH / 2, 0), (0, -V_GROOVE_DEPTH)])
groove = s3d.at(s3d.extrude("v_groove", groove_profile, V_GROOVE_DEPTH + GROOVE_CUTTER_OVERRUN), z=TOTAL_THICKNESS - V_GROOVE_DEPTH)
s3d.cut(result, groove)
s3d.hole(result, BOLT_HOLE_DIA, on=s3d.grid(2, 2, BOLT_SPACING, BOLT_SPACING))
s3d.chamfer(result, CHAMFER_DIST, angle=1)
