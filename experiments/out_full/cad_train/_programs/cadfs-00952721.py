import sand3d as s3d

RADIUS_X = 55.0
RADIUS_Y = 32.5
EXTRUSION_DEPTH = 100.0
EXTRUSION_OFFSET = 25.0
NOTCH_LENGTH = 6.0
NOTCH_WIDTH = 10.0

part = s3d.extrude("ExtrudedSketch", s3d.ellipse(2 * RADIUS_X, 2 * RADIUS_Y), EXTRUSION_DEPTH)
notches = s3d.extrude("notches", s3d.slot(NOTCH_LENGTH, NOTCH_WIDTH), EXTRUSION_DEPTH)
notches = s3d.at(notches, x=RADIUS_X, y=0)
other_notch = s3d.transform(s3d.copy(notches), mirror="x")
s3d.cut(part, notches, other_notch)