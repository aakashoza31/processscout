import sand3d as s3d
import math

MAJOR_RADIUS = 75.89
MINOR_RADIUS = 42.22
BASE_DEPTH = 25.4
LETTER_HEIGHT = 25.4
TEXT_SIZE = 35.0
ELLIPSE_ANGLE = -0.0302
TEXT_ANGLE = 0.0363

base = s3d.extrude("EllipseBase", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), BASE_DEPTH)
base = s3d.at(base, rz=ELLIPSE_ANGLE)
lettering = s3d.extrude("LauraText", s3d.text("Laura", TEXT_SIZE), LETTER_HEIGHT)
lettering = s3d.at(lettering, z=BASE_DEPTH - 0.01, rz=TEXT_ANGLE)
s3d.join(base, lettering)