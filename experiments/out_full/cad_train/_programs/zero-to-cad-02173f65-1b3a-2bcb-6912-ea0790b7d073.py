import sand3d as s3d
import math

PIPE_DIAMETER = 30.0
FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 5.0
LIP_OUTER_DIAMETER = 70.0
LIP_HEIGHT = 3.0
CHAMFER_SIZE = 1.0
CLEARANCE_HOLE_DIAMETER = 5.0

pipe_radius = PIPE_DIAMETER / 2
flange_radius = FLANGE_DIAMETER / 2
lip_outer_radius = LIP_OUTER_DIAMETER / 2
arc_sagitta = 0.5
arc_chord = flange_radius - lip_outer_radius
arc_radius = arc_chord ** 2 / (8 * arc_sagitta) + arc_sagitta / 2
arc_center_height = FLANGE_THICKNESS - arc_radius + arc_sagitta
arc_start_angle = 90 - math.degrees(math.atan((arc_chord / 2) / (arc_radius - arc_sagitta)))
arc_end_angle = 180 - arc_start_angle

profile = s3d.poly([
    (pipe_radius + CHAMFER_SIZE, 0),
    (flange_radius - CHAMFER_SIZE, 0),
    (flange_radius, CHAMFER_SIZE),
    (flange_radius, FLANGE_THICKNESS - CHAMFER_SIZE),
    s3d.arc(center=((flange_radius + lip_outer_radius) / 2, arc_center_height), r=arc_radius, start=arc_start_angle, end=arc_end_angle),
    (lip_outer_radius, FLANGE_THICKNESS + LIP_HEIGHT - CHAMFER_SIZE),
    (lip_outer_radius - CHAMFER_SIZE, FLANGE_THICKNESS + LIP_HEIGHT),
    (pipe_radius + CHAMFER_SIZE, FLANGE_THICKNESS + LIP_HEIGHT),
    (pipe_radius, FLANGE_THICKNESS + LIP_HEIGHT - CHAMFER_SIZE),
    (pipe_radius, CHAMFER_SIZE),
])
result = s3d.revolve("revolved_flange", profile)