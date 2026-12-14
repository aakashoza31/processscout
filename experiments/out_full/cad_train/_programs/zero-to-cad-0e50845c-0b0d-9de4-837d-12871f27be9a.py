import sand3d as s3d
import math

NUM_TEETH = 28
MODULE = 2.0
PRESSURE_ANGLE_DEG = 20.0
CONE_ANGLE_DEG = 45.0
CHAMFER_SIZE = 1.0
BORE_RADIUS = 5.0
HUB_RADIUS = 15.0
KEYWAY_WIDTH = 3.0
KEYWAY_DEPTH = 4.0
MOUNT_PLATE_THICKNESS = 2.0

PITCH_DIA = MODULE * NUM_TEETH
ADDENDUM = MODULE
DEDENDUM = 1.25 * MODULE
ROOT_DIA = PITCH_DIA - 2 * DEDENDUM
ROOT_RADIUS = ROOT_DIA / 2
OUTER_DIA = PITCH_DIA + 2 * ADDENDUM
OUTER_RADIUS = OUTER_DIA / 2
GEAR_HEIGHT = OUTER_RADIUS - HUB_RADIUS
TOOTH_ANGLE = 360 / NUM_TEETH
GAP_RATIO = 0.4
GAP_ANGLE = TOOTH_ANGLE * GAP_RATIO
CHORD_LENGTH = 2 * OUTER_RADIUS * math.sin(math.radians(GAP_ANGLE / 2))
RADIAL_WIDTH = OUTER_RADIUS - ROOT_RADIUS
CUTTER_EXTRA_DEPTH = GEAR_HEIGHT

gear = s3d.extrude("gear body", s3d.circle(HUB_RADIUS * 2), GEAR_HEIGHT, taper=-CONE_ANGLE_DEG)
s3d.hole(gear, BORE_RADIUS * 2)
keyway = s3d.box("keyway cutter", KEYWAY_WIDTH, KEYWAY_DEPTH, GEAR_HEIGHT + CUTTER_EXTRA_DEPTH)
keyway = s3d.at(keyway, x=HUB_RADIUS / 2)
gear = s3d.cut(gear, keyway)
tooth_gap = s3d.box("tooth gap cutter", RADIAL_WIDTH, CHORD_LENGTH, GEAR_HEIGHT + CUTTER_EXTRA_DEPTH)
tooth_gap = s3d.at(tooth_gap, x=ROOT_RADIUS + RADIAL_WIDTH / 2)
gear = s3d.cut(gear, s3d.at(tooth_gap, on=s3d.ring(NUM_TEETH, 0)))

plate_bevel = s3d.cone("plate bevel", OUTER_RADIUS * 2, CHAMFER_SIZE, d2=(OUTER_RADIUS - CHAMFER_SIZE) * 2)
plate_upper_height = MOUNT_PLATE_THICKNESS - CHAMFER_SIZE
plate_upper = s3d.at(s3d.cylinder("plate upper", OUTER_RADIUS * 2, plate_upper_height), z=CHAMFER_SIZE)
plate_bevel = s3d.join(plate_bevel, plate_upper)
gear = s3d.join(gear, plate_bevel)
