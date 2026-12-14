import sand3d as s3d
import math
KNOB_OUTER_DIAMETER = 40.0
KNOB_TOTAL_HEIGHT = 30.0
FLANGE_EXTRA_RADIUS = 6.0
FLANGE_HEIGHT = 4.0
DOME_RADIUS = 20.0
DOME_HEIGHT = 6.0
PILOT_HOLE_DIAMETER = 3.0
KNURL_TOOTH_WIDTH = 2.0
KNURL_TOOTH_DEPTH = 1.0
KNURL_PITCH = 5.0
CHAMFER_DISTANCE = 0.8
OVERLAP = 0.2
base_height = KNOB_TOTAL_HEIGHT - FLANGE_HEIGHT - DOME_HEIGHT
knurl_count = int(math.floor(math.pi * KNOB_OUTER_DIAMETER / KNURL_PITCH))
knob = s3d.cylinder("knob", KNOB_OUTER_DIAMETER, base_height)
flange = s3d.cylinder("flange", KNOB_OUTER_DIAMETER + 2 * FLANGE_EXTRA_RADIUS, FLANGE_HEIGHT)
s3d.join(knob, flange)
upper_height = DOME_HEIGHT - CHAMFER_DISTANCE
upper = s3d.at(s3d.cylinder("upper", 2 * DOME_RADIUS, upper_height), z=KNOB_TOTAL_HEIGHT - DOME_HEIGHT)
s3d.join(knob, upper)
bevel = s3d.at(s3d.cone("top bevel", 2 * DOME_RADIUS, CHAMFER_DISTANCE, d2=2 * (DOME_RADIUS - CHAMFER_DISTANCE)), z=KNOB_TOTAL_HEIGHT - CHAMFER_DISTANCE)
s3d.join(knob, bevel)
tooth = s3d.box("knurl ridge", KNURL_TOOTH_DEPTH, KNURL_TOOTH_WIDTH, KNOB_TOTAL_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(knurl_count, KNOB_OUTER_DIAMETER / 2 + KNURL_TOOTH_DEPTH / 2 - OVERLAP))
s3d.join(knob, teeth)
s3d.hole(knob, PILOT_HOLE_DIAMETER, csk=(PILOT_HOLE_DIAMETER + 2 * CHAMFER_DISTANCE, 90))