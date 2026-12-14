import sand3d as s3d
BACK_WIDTH = 70
BACK_HEIGHT = 40
FRONT_WIDTH = 50
FRONT_HEIGHT = 30
DEPTH = 12
CHAMFER = 0.8
HOLE_DIAMETER = 3.2
HOLE_SPACING_X = 20
HOLE_SPACING_Z = 20
back_frame = s3d.Frame((0, 6, 0), normal=(0, 1, 0), up=(0, 0, 1))
front_frame = s3d.Frame((0, -6, 0), normal=(0, 1, 0), up=(0, 0, 1))
body = s3d.loft("EmergencyBracket", s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), on=back_frame), s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), on=front_frame))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Z, on=back_frame))