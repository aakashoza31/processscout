import sand3d as s3d
import math
BODY_LENGTH = 30.0
BODY_WIDTH = 17.0
BODY_THICKNESS = 8.0
CORNER_RADIUS = 1.0
ELLIPSE_CENTER_X = 9.0
ELLIPSE_CENTER_Y = 3.65
ELLIPSE_MAJOR_RADIUS = 2.55
ELLIPSE_MINOR_RADIUS = 1.31
ELLIPSE_ANGLE = math.degrees(math.atan2(0.691, -0.723))
ELLIPSE_DEPTH = 10.0
TEXT_SIZE = 4.2
TEXT_DEPTH = 10.0
TEXT_CENTER_X = 1.5
TEXT_CENTER_Y = 0.0
TEXT_ANGLE = 90.0
body = s3d.extrude("Body", s3d.rect(BODY_LENGTH, BODY_WIDTH, r=CORNER_RADIUS), BODY_THICKNESS)
ellipse = s3d.ellipse(2 * ELLIPSE_MAJOR_RADIUS, 2 * ELLIPSE_MINOR_RADIUS)
ellipse_cut = s3d.extrude("Elliptical pocket", ellipse, BODY_THICKNESS + 2)
ellipse_cut = s3d.at(ellipse_cut, x=ELLIPSE_CENTER_X, y=ELLIPSE_CENTER_Y, z=-1, rz=ELLIPSE_ANGLE)
s3d.cut(body, ellipse_cut)
text_profile = s3d.text("meg!", TEXT_SIZE)
text_cut = s3d.extrude("Text cutter", text_profile, TEXT_DEPTH + 1)
text_cut = s3d.at(text_cut, x=TEXT_CENTER_X, y=TEXT_CENTER_Y, z=-TEXT_DEPTH + BODY_THICKNESS / 2, rz=TEXT_ANGLE)
s3d.cut(body, text_cut)