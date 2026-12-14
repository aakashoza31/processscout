import sand3d as s3d
import math

OVERALL_HEIGHT = 20.0
OUTER_RADIUS_BOTTOM = 45.0
OUTER_RADIUS_TOP = 35.0
CENTRAL_HOLE_DIAMETER = 20.0
SHELL_THICKNESS = 2.0
FILLET_RADIUS = 0.5
SLOT_COUNT = 6
SLOT_WIDTH = 3.0

central_hole_radius = CENTRAL_HOLE_DIAMETER / 2
slope = (OUTER_RADIUS_BOTTOM - OUTER_RADIUS_TOP) / OVERALL_HEIGHT
radial_offset = SHELL_THICKNESS * math.sqrt(1 + slope * slope)
cavity_bottom_z = SHELL_THICKNESS
cavity_top_z = OVERALL_HEIGHT - SHELL_THICKNESS
cavity_bottom_radius = OUTER_RADIUS_BOTTOM - slope * cavity_bottom_z - radial_offset
cavity_top_radius = OUTER_RADIUS_BOTTOM - slope * cavity_top_z - radial_offset
slot_radius = central_hole_radius + (OUTER_RADIUS_TOP - central_hole_radius) / 2
slot_length = OUTER_RADIUS_TOP - CENTRAL_HOLE_DIAMETER
cutter_depth = SHELL_THICKNESS + 1

housing = s3d.revolve("Housing", [(central_hole_radius, 0), (OUTER_RADIUS_BOTTOM, 0), (OUTER_RADIUS_TOP, OVERALL_HEIGHT), (central_hole_radius, OVERALL_HEIGHT)])
cavity = s3d.revolve("Cavity", [(central_hole_radius + SHELL_THICKNESS, cavity_bottom_z), (cavity_bottom_radius, cavity_bottom_z), (cavity_top_radius, cavity_top_z), (central_hole_radius + SHELL_THICKNESS, cavity_top_z)])
s3d.cut(housing, cavity)
s3d.fillet(housing, FILLET_RADIUS, edges="top")
slot = s3d.box("Slot cutter", SLOT_WIDTH, slot_length, cutter_depth)
s3d.cut(housing, s3d.at(slot, z=OVERALL_HEIGHT-cutter_depth, on=s3d.ring(SLOT_COUNT, slot_radius)))