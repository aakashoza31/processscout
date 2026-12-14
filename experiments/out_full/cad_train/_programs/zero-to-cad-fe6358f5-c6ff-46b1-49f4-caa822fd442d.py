import sand3d as s3d
import math

MODULE = 5.0
NUM_TEETH = 16
CLEARANCE = 0.2
GEAR_THICKNESS = 10.0
OUTER_FILLET_RADIUS = 0.5
SLOT_WIDTH = 3.0

PITCH_DIAMETER = MODULE * NUM_TEETH
ADDENDUM = MODULE
DEDENDUM = MODULE + CLEARANCE
OUTER_RADIUS = PITCH_DIAMETER / 2.0 + ADDENDUM
ROOT_RADIUS = PITCH_DIAMETER / 2.0 - DEDENDUM
TOOTH_THICKNESS = math.pi * MODULE / 2.0
SLOT_DEPTH = OUTER_RADIUS - ROOT_RADIUS - 1.0
CUTTER_EXTRA = CLEARANCE
CUTTER_HEIGHT = GEAR_THICKNESS + 2.0 * CUTTER_EXTRA
CUTTER_DEPTH = OUTER_RADIUS - ROOT_RADIUS + CUTTER_EXTRA

gear = s3d.revolve("gear", [(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, GEAR_THICKNESS - OUTER_FILLET_RADIUS), (OUTER_RADIUS - OUTER_FILLET_RADIUS, GEAR_THICKNESS), (0, GEAR_THICKNESS)])
tooth_cutter = s3d.box("tooth_cut", CUTTER_DEPTH, TOOTH_THICKNESS, CUTTER_HEIGHT)
tooth_cutter = s3d.at(tooth_cutter, x=CUTTER_DEPTH / 2.0, z=GEAR_THICKNESS / 2.0)
tooth_cutters = s3d.at(tooth_cutter, on=s3d.ring(NUM_TEETH, ROOT_RADIUS))
s3d.cut(gear, tooth_cutters)
slot_cutter_depth = SLOT_DEPTH + CUTTER_EXTRA
slot_cutter = s3d.box("slot_cut", slot_cutter_depth, SLOT_WIDTH, CUTTER_HEIGHT)
slot_cutter = s3d.at(slot_cutter, x=slot_cutter_depth / 2.0, z=GEAR_THICKNESS / 2.0)
slot_frames = s3d.ring(NUM_TEETH, ROOT_RADIUS, start=180.0 / NUM_TEETH)
slot_cutters = s3d.at(slot_cutter, on=slot_frames)
s3d.cut(gear, slot_cutters)