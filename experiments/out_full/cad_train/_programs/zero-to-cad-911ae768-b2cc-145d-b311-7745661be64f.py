import sand3d as s3d
import math

BODY_LENGTH = 80.0
BODY_WIDTH = 30.0
BODY_THICKNESS = 10.0
JAW_HEIGHT = 20.0
JAW_THICKNESS = 8.0
POCKET_DIAMETER = 25.0
POCKET_DEPTH = 6.0
POCKET_TAPER_ANGLE = 10.0
SCREW_DIAMETER = 5.0
SCREW_HEAD_DIAMETER = 10.0
SCREW_HEAD_ANGLE = 90.0
CHAMFER_DIST = 0.5

pocket_bottom_radius = POCKET_DIAMETER / 2 - POCKET_DEPTH * math.tan(math.radians(POCKET_TAPER_ANGLE / 2))
base = s3d.box("Clamp body", BODY_LENGTH, BODY_WIDTH, BODY_THICKNESS)
s3d.at(base, z=BODY_THICKNESS)

def jaw(x):
    return s3d.at(s3d.extrude("Jaw", s3d.rect(JAW_THICKNESS, BODY_THICKNESS), JAW_HEIGHT), x=x, y=-BODY_THICKNESS / 2)

s3d.join(base, jaw(-BODY_LENGTH / 2 + JAW_THICKNESS / 2), jaw(BODY_LENGTH / 2 - JAW_THICKNESS / 2))
pocket = s3d.at(s3d.cone("tapered pocket cutter", 2 * pocket_bottom_radius, POCKET_DEPTH + BODY_THICKNESS, d2=POCKET_DIAMETER), z=BODY_THICKNESS - POCKET_DEPTH)
s3d.cut(base, pocket)
s3d.chamfer(base, CHAMFER_DIST, edges="top")