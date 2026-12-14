import sand3d as s3d
import math
RADIUS = 38.1
CENTER_SPACING = 38.1
TRIANGLE_HEIGHT = CENTER_SPACING * math.sqrt(3) / 2
PLATE_OFFSET = 25.4
PLATE_THICKNESS = 2.54
TEXT_DEPTH = 6.0
TEXT_CUTTER_BOTTOM = PLATE_OFFSET - 1.0
TEXT_SIZE_C = 10.73
TEXT_SIZE_T = 10.94

plate = s3d.cylinder("plate", RADIUS * 2, PLATE_THICKNESS)
plate = s3d.intersect(plate, s3d.at(s3d.cylinder("circle two", RADIUS * 2, PLATE_THICKNESS), x=-CENTER_SPACING))
plate = s3d.intersect(plate, s3d.at(s3d.cylinder("circle three", RADIUS * 2, PLATE_THICKNESS), x=-CENTER_SPACING / 2, y=TRIANGLE_HEIGHT))
plate = s3d.at(plate, x=CENTER_SPACING / 2, y=-TRIANGLE_HEIGHT / 3)
letter_c = s3d.extrude("C cutter", s3d.text("C", TEXT_SIZE_C), TEXT_DEPTH)
letter_c = s3d.at(letter_c, x=-7.1 + CENTER_SPACING / 2, y=-2.15 - TRIANGLE_HEIGHT / 3, z=TEXT_CUTTER_BOTTOM - PLATE_OFFSET, rz=60)
letter_t = s3d.extrude("T cutter", s3d.text("T", TEXT_SIZE_T), TEXT_DEPTH)
letter_t = s3d.at(letter_t, x=-21.58 + CENTER_SPACING / 2, y=3.41 - TRIANGLE_HEIGHT / 3, z=TEXT_CUTTER_BOTTOM - PLATE_OFFSET, rz=120)
s3d.cut(plate, letter_c, letter_t)