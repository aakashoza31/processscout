import sand3d as s3d
import math

KNOB_DIAMETER = 80.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 4.0
TOP_TAB_WIDTH = 30.0
TOP_TAB_HEIGHT = 10.0
TOP_TAB_THICKNESS = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 50.0
V_GROOVE_DEPTH = 2.0
V_GROOVE_ANGLE = 30.0
CHAMFER_DISTANCE = 1.0

body = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
cavity = s3d.at(s3d.cylinder("underside cavity", KNOB_DIAMETER - 2 * WALL_THICKNESS, KNOB_HEIGHT - WALL_THICKNESS), z=0)
s3d.cut(body, cavity)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(z=KNOB_HEIGHT - WALL_THICKNESS / 2))
half_angle = math.radians(V_GROOVE_ANGLE / 2)
v_offset = V_GROOVE_DEPTH / math.tan(half_angle)
groove_y = TOP_TAB_HEIGHT / 2 + TOP_TAB_THICKNESS / 2
groove_profile = s3d.poly([(-v_offset, V_GROOVE_DEPTH), (v_offset, V_GROOVE_DEPTH), (0, 0)])
groove = s3d.extrude("V groove cutter", groove_profile, KNOB_HEIGHT + WALL_THICKNESS)
groove = s3d.at(groove, y=groove_y, z=KNOB_HEIGHT - V_GROOVE_DEPTH)
s3d.cut(body, groove)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
