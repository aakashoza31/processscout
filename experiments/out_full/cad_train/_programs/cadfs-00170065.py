import sand3d as s3d

OUTER_RADIUS = 76.2
STRAIGHT_LENGTH = 180.85
THICKNESS = 25.4
HOLE_CENTER_Y = -88.8
HOLE_MAJOR_RADIUS = 113.38
HOLE_MINOR_RADIUS = 59.65

part = s3d.extrude("Part", s3d.slot(STRAIGHT_LENGTH + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), THICKNESS)
part = s3d.at(part, rz=90)
opening = s3d.ellipse(2 * HOLE_MINOR_RADIUS, 2 * HOLE_MAJOR_RADIUS)
opening_tool = s3d.at(s3d.extrude("Ellipse cutter", opening, THICKNESS + 2), y=HOLE_CENTER_Y + STRAIGHT_LENGTH / 2, z=-1)
part = s3d.cut(part, opening_tool)