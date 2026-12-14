import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 100.0
WALL_THICKNESS = 2.0
GROOVE_WIDTH = 15.0
GROOVE_DEPTH = 1.5
NOTCH_WIDTH = 10.0
NOTCH_HEIGHT = 12.0
SCREW_HOLE_DIAMETER = 4.0
CHAMFER_DIST = 0.2

body = s3d.cylinder("Parametric hollow cylinder", OUTER_DIAMETER, LENGTH)
s3d.cut(body, s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
groove = s3d.at(s3d.box("groove cutter", GROOVE_DEPTH, GROOVE_WIDTH, LENGTH), x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2 - GROOVE_DEPTH / 2)
s3d.cut(body, groove)
notch = s3d.at(s3d.box("notch cutter", WALL_THICKNESS + 0.02, NOTCH_WIDTH, NOTCH_HEIGHT), x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2 + (WALL_THICKNESS + 0.02) / 2, z=LENGTH / 2 - NOTCH_HEIGHT / 2)
s3d.cut(body, notch)
s3d.hole(body, SCREW_HOLE_DIAMETER, on=s3d.ring(3, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2).turn(rx=0, ry=0, rz=0))