import sand3d as s3d
import math
SHEET_THICKNESS = 2.0
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0
V_GROOVE_DEPTH = 4.0
V_GROOVE_ANGLE = 60.0
PILOT_HOLE_DIA = 4.0
PILOT_HOLE_OFFSET = 20.0
EDGE_CHAMFER = 0.5
VG_HEIGHT = V_GROOVE_DEPTH / (2 * math.tan(math.radians(V_GROOVE_ANGLE) / 2))
base = s3d.box("base", ARM_WIDTH, ARM_LENGTH, SHEET_THICKNESS)
rib_length = ARM_LENGTH - 2 * RIB_SPACING
rib_frames = s3d.grid(2, 1, ARM_WIDTH - RIB_WIDTH)
upper_ribs = s3d.at(s3d.box("upper ribs", RIB_WIDTH, rib_length, SHEET_THICKNESS), on=rib_frames, y=35)
lower_ribs = s3d.at(s3d.box("lower ribs", RIB_WIDTH, rib_length, SHEET_THICKNESS), on=rib_frames, y=-25)
s3d.join(base, upper_ribs, lower_ribs)
groove_profile = s3d.poly([(0, -V_GROOVE_DEPTH / 2), (VG_HEIGHT, V_GROOVE_DEPTH / 2), (-VG_HEIGHT, V_GROOVE_DEPTH / 2)])
groove = s3d.at(s3d.extrude("groove cutter", groove_profile, SHEET_THICKNESS), x=ARM_WIDTH / 2 - 0.001, ry=90)
s3d.cut(base, groove)
s3d.chamfer(base, EDGE_CHAMFER, edges="side")
s3d.at(base, y=-5)