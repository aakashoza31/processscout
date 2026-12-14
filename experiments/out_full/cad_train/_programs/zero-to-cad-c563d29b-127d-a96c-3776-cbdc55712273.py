import sand3d as s3d
import math

HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_THICKNESS = 10.0
V_CUT_DEPTH = 6.0
V_CUT_ANGLE = 60.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_OFFSET = 15.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
CHAMFER_DISTANCE = 1.0

v_half_base = V_CUT_DEPTH * math.tan(math.radians(V_CUT_ANGLE / 2))
body = s3d.extrude("Handle", s3d.poly([(-HANDLE_WIDTH / 2, -HANDLE_THICKNESS / 2), (HANDLE_WIDTH / 2, -HANDLE_THICKNESS / 2), (HANDLE_WIDTH / 2, HANDLE_THICKNESS / 2), (v_half_base, HANDLE_THICKNESS / 2), (0, HANDLE_THICKNESS / 2 - V_CUT_DEPTH), (-v_half_base, HANDLE_THICKNESS / 2), (-HANDLE_WIDTH / 2, HANDLE_THICKNESS / 2)]), HANDLE_LENGTH)
body = s3d.at(body, z=40)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, HANDLE_LENGTH), y=-HANDLE_THICKNESS / 2 + RIB_HEIGHT / 2)
s3d.join(body, rib)
hole_frames = s3d.grid(1, 4, 0, HOLE_SPACING, on=s3d.Frame((0, 0, 45), normal=(0, 1, 0)))
s3d.hole(body, HOLE_DIAMETER, depth=HANDLE_WIDTH + 2 * RIB_HEIGHT + HANDLE_THICKNESS, on=hole_frames)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")