import sand3d as s3d
import math

MODULE = 2.0
NUM_TEETH = 20
GEAR_THICKNESS = 10.0
HELIX_TOTAL_TWIST = 45.0
SEAT_DIAMETER = 12.0
SEAT_DEPTH = 4.0
CHAMFER_DISTANCE = 0.8
PITCH_RADIUS = MODULE * NUM_TEETH / 2
OUTER_RADIUS = PITCH_RADIUS + MODULE
ROOT_RADIUS = PITCH_RADIUS - 1.25 * MODULE
TOOTH_ANGLE = 360.0 / NUM_TEETH / 2.0

profile = s3d.poly([
    (OUTER_RADIUS * math.cos(math.radians(-TOOTH_ANGLE)), OUTER_RADIUS * math.sin(math.radians(-TOOTH_ANGLE))),
    (OUTER_RADIUS * math.cos(math.radians(TOOTH_ANGLE)), OUTER_RADIUS * math.sin(math.radians(TOOTH_ANGLE))),
    (ROOT_RADIUS * math.cos(math.radians(TOOTH_ANGLE)), ROOT_RADIUS * math.sin(math.radians(TOOTH_ANGLE))),
    (ROOT_RADIUS * math.cos(math.radians(-TOOTH_ANGLE)), ROOT_RADIUS * math.sin(math.radians(-TOOTH_ANGLE))),
])
tooth = s3d.extrude("TwistedTooth", profile, GEAR_THICKNESS, twist=HELIX_TOTAL_TWIST)
s3d.chamfer(tooth, CHAMFER_DISTANCE, angle=20.0)
tooth = s3d.transform(tooth, x=-16.27, y=-7.13)