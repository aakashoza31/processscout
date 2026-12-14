import sand3d as s3d
import math

BACK_WIDTH = 80.0
BACK_HEIGHT = 60.0
FRONT_WIDTH = 78.0
FRONT_HEIGHT = 30.0
FRONT_ANGLE = 10.0
FRONT_HEIGHT_OFFSET = 15.0
DEPTH = 20.0
LIP_THICKNESS = 5.0
LIP_CHAMFER = 1.0
CAVITY_WIDTH = 60.0
CAVITY_HEIGHT = 40.0
CAVITY_DEPTH = 8.0
HOLE_DIAMETER = 4.5
HOLE_CSK_DIAMETER = 8.0
HOLE_DEPTH = 5.0
HOLE_SPACING = 30.0
HOLE_ROW_OFFSET = 20.0

base = s3d.box("Fuse holder", BACK_WIDTH, BACK_HEIGHT, DEPTH)
lip = s3d.extrude("Lip", s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), LIP_THICKNESS, both=True)
lip = s3d.at(lip, rx=FRONT_ANGLE, y=FRONT_HEIGHT_OFFSET - math.sin(math.radians(FRONT_ANGLE)) * LIP_THICKNESS / 2, z=DEPTH + math.cos(math.radians(FRONT_ANGLE)) * LIP_THICKNESS / 2)
s3d.join(base, lip)
cavity = s3d.extrude("Cavity cutter", s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), CAVITY_DEPTH + 1, both=True)
cavity = s3d.at(cavity, rx=FRONT_ANGLE, y=FRONT_HEIGHT_OFFSET, z=DEPTH + LIP_THICKNESS - CAVITY_DEPTH / 2)
s3d.cut(base, cavity)
hole_frames = [s3d.Frame((-HOLE_SPACING / 2, 0, 0), normal=(0, 0, -1)), s3d.Frame((HOLE_SPACING / 2, 0, 0), normal=(0, 0, -1)), s3d.Frame((0, HOLE_ROW_OFFSET, 0), normal=(0, 0, -1))]
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, csk=(HOLE_CSK_DIAMETER, 90), on=hole_frames)
s3d.chamfer(base, LIP_CHAMFER, edges="bottom")