import sand3d as s3d
import math

PLATE_WIDTH = 600.0
PLATE_LENGTH = 4000.0
PLATE_THICKNESS = 25.0
UPPER_CIRCLE_RADIUS = 149.22
LOWER_CIRCLE_RADIUS = 155.52
VERTICAL_ELLIPSE_MAJOR_RADIUS = 300.0
VERTICAL_ELLIPSE_MINOR_RADIUS = 150.0
HORIZONTAL_ELLIPSE_MAJOR_RADIUS = 230.92
HORIZONTAL_ELLIPSE_MINOR_RADIUS = 144.9
ANGLED_ELLIPSE_MAJOR_RADIUS = 212.18
ANGLED_ELLIPSE_MINOR_RADIUS = 127.58
ANGLED_ELLIPSE_ANGLE = math.degrees(math.atan2(0.768, 0.64))

# Opening centres in millimetres, translated from the source's lower-left plate coordinates; rounded to 0.01.
UPPER_CIRCLE_CENTER = (-110.98, 1538.07)
LOWER_CIRCLE_CENTER = (57.71, 1209.14)
VERTICAL_ELLIPSE_CENTERS = [(0, -500), (0, 500)]
HORIZONTAL_ELLIPSE_CENTER = (-31.21, -1335.31)
ANGLED_ELLIPSE_CENTER = (-92.34, -1763.19)

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
s3d.hole(plate, 2 * UPPER_CIRCLE_RADIUS, on=UPPER_CIRCLE_CENTER)
s3d.hole(plate, 2 * LOWER_CIRCLE_RADIUS, on=LOWER_CIRCLE_CENTER)
vertical_tool = s3d.extrude("Vertical ellipse cutter", s3d.ellipse(2 * VERTICAL_ELLIPSE_MAJOR_RADIUS, 2 * VERTICAL_ELLIPSE_MINOR_RADIUS), 2 * PLATE_THICKNESS)
vertical_tools = s3d.at(vertical_tool, on=[s3d.Frame((x, y, -PLATE_THICKNESS / 2)).turn(rz=90) for x, y in VERTICAL_ELLIPSE_CENTERS])
horizontal_tool = s3d.extrude("Horizontal ellipse cutter", s3d.ellipse(2 * HORIZONTAL_ELLIPSE_MAJOR_RADIUS, 2 * HORIZONTAL_ELLIPSE_MINOR_RADIUS), 2 * PLATE_THICKNESS)
horizontal_tool = s3d.at(horizontal_tool, x=HORIZONTAL_ELLIPSE_CENTER[0], y=HORIZONTAL_ELLIPSE_CENTER[1], z=-PLATE_THICKNESS / 2)
angled_tool = s3d.extrude("Angled ellipse cutter", s3d.ellipse(2 * ANGLED_ELLIPSE_MAJOR_RADIUS, 2 * ANGLED_ELLIPSE_MINOR_RADIUS), 2 * PLATE_THICKNESS)
angled_tool = s3d.at(angled_tool, x=ANGLED_ELLIPSE_CENTER[0], y=ANGLED_ELLIPSE_CENTER[1], z=-PLATE_THICKNESS / 2, rz=ANGLED_ELLIPSE_ANGLE)
s3d.cut(plate, vertical_tools, horizontal_tool, angled_tool)