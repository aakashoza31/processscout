import sand3d as s3d

GEAR_TEETH = 16
PITCH_DIAMETER = 80.0
BASE_RADIUS = PITCH_DIAMETER / 2.0
BODY_THICKNESS = 12.0
TOOTH_HEIGHT = 10.0
TOOTH_WIDTH = 6.0
ROOT_FILLET = 0.5
OVERLAP = 0.2
KEY_WIDTH = 5.0
KEY_LENGTH = 30.0
KEY_DEPTH = 6.0
SHAFT_DIA = 8.0
MOUNT_HOLE_DIA = 4.0
MOUNT_RADIUS = BASE_RADIUS - 5.0
MOUNT_COUNT = 4
CHAMFER_SIZE = 0.5

TOOTH_CENTER_RADIUS = BASE_RADIUS + TOOTH_HEIGHT / 2.0 - OVERLAP
base = s3d.cylinder("gear", PITCH_DIAMETER, BODY_THICKNESS)
tooth = s3d.extrude("tooth", s3d.rect(TOOTH_HEIGHT, TOOTH_WIDTH), BODY_THICKNESS, both=True)
s3d.fillet(tooth, ROOT_FILLET, edges="top bottom")
teeth = s3d.at(tooth, on=s3d.ring(GEAR_TEETH, TOOTH_CENTER_RADIUS))
s3d.join(base, teeth)
s3d.pocket(base, s3d.rect(KEY_WIDTH, KEY_LENGTH), depth=KEY_DEPTH, on=base.face("top"))
s3d.hole(base, SHAFT_DIA)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_COUNT, MOUNT_RADIUS))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")