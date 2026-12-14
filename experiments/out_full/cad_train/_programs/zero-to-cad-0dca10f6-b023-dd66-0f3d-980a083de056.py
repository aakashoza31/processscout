import sand3d as s3d
import math

KNOB_OUTER_RADIUS = 20.0
KNOB_HEIGHT = 45.0
GRIP_LENGTH = 15.0
GRIP_START_RADIUS = 18.0
GRIP_END_RADIUS = 12.0
CENTRAL_HOLE_RADIUS = 4.0
TOP_FILLET_RADIUS = 2.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 4.0
SLOT_THICKNESS = 5.0

cone_dr = GRIP_END_RADIUS - KNOB_OUTER_RADIUS
cone_length = math.hypot(cone_dr, GRIP_LENGTH)
unit_r = cone_dr / cone_length
unit_z = GRIP_LENGTH / cone_length
normal_r = GRIP_LENGTH / cone_length
outer_center_z = KNOB_HEIGHT - TOP_FILLET_RADIUS
outer_center_r = KNOB_OUTER_RADIUS + (outer_center_z - (KNOB_HEIGHT - GRIP_LENGTH)) * unit_r + TOP_FILLET_RADIUS * normal_r
cone_start = (KNOB_OUTER_RADIUS, KNOB_HEIGHT - GRIP_LENGTH)
tangent_distance = (outer_center_r - cone_start[0]) * unit_r + (outer_center_z - cone_start[1]) * unit_z
outer_tangent = (cone_start[0] + tangent_distance * unit_r, cone_start[1] + tangent_distance * unit_z)
outer_start_angle = math.degrees(math.atan2(outer_tangent[1] - outer_center_z, outer_tangent[0] - outer_center_r))

knob = s3d.revolve("Knob", [(CENTRAL_HOLE_RADIUS, 0), (KNOB_OUTER_RADIUS, 0), (KNOB_OUTER_RADIUS, KNOB_HEIGHT - GRIP_LENGTH), outer_tangent, s3d.arc(center=(outer_center_r, outer_center_z), r=TOP_FILLET_RADIUS, start=outer_start_angle, end=0), (outer_center_r, KNOB_HEIGHT), (CENTRAL_HOLE_RADIUS + TOP_FILLET_RADIUS, KNOB_HEIGHT), s3d.arc(center=(CENTRAL_HOLE_RADIUS + TOP_FILLET_RADIUS, KNOB_HEIGHT - TOP_FILLET_RADIUS), r=TOP_FILLET_RADIUS, start=90, end=0), (CENTRAL_HOLE_RADIUS, 0)])
cutter = s3d.box("slot cutter", SLOT_WIDTH, SLOT_THICKNESS, KNOB_HEIGHT + SLOT_DEPTH)
cutter = s3d.at(cutter, x=KNOB_OUTER_RADIUS, z=-(KNOB_HEIGHT + SLOT_DEPTH) / 2 + SLOT_DEPTH / 2)
s3d.cut(knob, cutter)
s3d.at(knob, x=0.063)