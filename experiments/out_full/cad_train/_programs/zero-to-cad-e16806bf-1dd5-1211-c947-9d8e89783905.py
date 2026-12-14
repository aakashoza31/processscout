import sand3d as s3d
import math

TEETH_COUNT = 14
PITCH_DIAMETER = 40.0
ROOT_RADIUS = PITCH_DIAMETER / 2.0
TOOTH_DEPTH = 5.0
OUTER_RADIUS = ROOT_RADIUS + TOOTH_DEPTH
GEAR_THICKNESS = 10.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 3.0
HOLE_CIRCLE_RADIUS = 15.0
HOLE_COUNT = 6

GEAR_PROFILE = s3d.poly([
    (OUTER_RADIUS, 0),
    (ROOT_RADIUS * math.cos(math.radians(360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(2 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(2 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(3 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(3 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(4 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(4 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(5 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(5 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(6 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(6 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(7 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(7 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(8 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(8 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(9 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(9 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(10 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(10 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(11 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(11 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(12 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(12 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(13 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(13 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(14 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(14 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(15 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(15 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(16 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(16 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(17 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(17 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(18 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(18 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(19 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(19 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(20 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(20 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(21 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(21 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(22 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(22 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(23 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(23 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(24 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(24 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(25 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(25 * 360 / (TEETH_COUNT * 2)))),
    (OUTER_RADIUS * math.cos(math.radians(26 * 360 / (TEETH_COUNT * 2))), OUTER_RADIUS * math.sin(math.radians(26 * 360 / (TEETH_COUNT * 2)))),
    (ROOT_RADIUS * math.cos(math.radians(27 * 360 / (TEETH_COUNT * 2))), ROOT_RADIUS * math.sin(math.radians(27 * 360 / (TEETH_COUNT * 2)))),
])
GEAR = s3d.extrude("Gear", GEAR_PROFILE, GEAR_THICKNESS)
s3d.hole(GEAR, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))