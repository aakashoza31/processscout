import sand3d as s3d
import math

MODULE = 2.0
NUM_TEETH = 30
PRESSURE_ANGLE_DEG = 20.0
BORE_DIA = 10.0
THICKNESS = 20.0
HUB_DIA = 30.0
CHAMFER = 0.5
MOUNT_HOLE_DIA = 5.0
KEYWAY_WIDTH = 4.0
POCKET_WIDTH = 18.0
POCKET_HEIGHT = 9.0

PITCH_DIA = MODULE * NUM_TEETH
ADDENDUM = MODULE
DEDENDUM = 1.25 * MODULE
OUTER_DIA = PITCH_DIA + 2 * ADDENDUM
ROOT_DIA = PITCH_DIA - 2 * DEDENDUM
BASE_DIA = PITCH_DIA * math.cos(math.radians(PRESSURE_ANGLE_DEG))
ROOT_RADIUS = ROOT_DIA / 2
OUTER_RADIUS = OUTER_DIA / 2
BASE_RADIUS = BASE_DIA / 2
HUB_RADIUS = HUB_DIA / 2
HALF_TOOTH_WIDTH = (math.pi * MODULE) / 4

body = s3d.cylinder("Gear body", OUTER_DIA, THICKNESS)
s3d.hole(body, BORE_DIA)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.ring(4, HUB_RADIUS - MOUNT_HOLE_DIA))
keyway = s3d.extrude("Keyway cutter", s3d.slot(HUB_DIA, KEYWAY_WIDTH), THICKNESS)
s3d.cut(body, keyway)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=THICKNESS / 2, on=body.face("bottom"))
s3d.chamfer(body, CHAMFER, edges="top")