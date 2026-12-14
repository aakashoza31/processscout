import sand3d as s3d

WORM_DIAMETER = 20.0
WORM_LENGTH = 40.0
WORM_REVOLUTIONS = 2.0
WORM_TWIST = WORM_REVOLUTIONS * 360.0
WORM_TOOTH_HEIGHT = 4.0
WORM_TOOTH_WIDTH = 2.0
HEAD_HOLE_DIAMETER = 6.0
GEAR_MODULE = 2.0
GEAR_TEETH = 20
GEAR_BASE_RADIUS = GEAR_MODULE * GEAR_TEETH / 2.0
GEAR_THICKNESS = 10.0
TOOTH_DEPTH_GEAR = 3.0
TOOTH_WIDTH_GEAR = 4.0
POCKET_CLEARANCE = 2.0
POCKET_DEPTH = GEAR_THICKNESS / 2.0
CHAMFER_SIZE = 0.5

worm_core = s3d.cylinder("worm core", WORM_DIAMETER, WORM_LENGTH)
tooth_center = WORM_DIAMETER / 2.0 - WORM_TOOTH_HEIGHT / 2.0
worm_tooth = s3d.extrude("twisted worm tooth", s3d.rect(WORM_TOOTH_WIDTH, WORM_TOOTH_HEIGHT), WORM_LENGTH, twist=WORM_TWIST, on=s3d.Frame((tooth_center, 0, 0)))
s3d.join(worm_core, worm_tooth)
s3d.hole(worm_core, HEAD_HOLE_DIAMETER)

gear = s3d.cylinder("gear base", GEAR_BASE_RADIUS * 2.0, GEAR_THICKNESS)
teeth = s3d.at(s3d.box("gear tooth", TOOTH_WIDTH_GEAR, TOOTH_DEPTH_GEAR, GEAR_THICKNESS), on=s3d.ring(GEAR_TEETH, GEAR_BASE_RADIUS + TOOTH_DEPTH_GEAR / 2.0), z=GEAR_THICKNESS)
s3d.join(gear, teeth)
s3d.pocket(gear, s3d.circle(WORM_DIAMETER + POCKET_CLEARANCE), depth=POCKET_DEPTH, on=gear.face("bottom"))
s3d.join(gear, worm_core)
