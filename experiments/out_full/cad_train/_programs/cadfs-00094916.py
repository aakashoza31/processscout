import sand3d as s3d

OUTER_RADIUS = 35.0
INNER_RADIUS = 15.0
OUTER_CENTER_OFFSET = 40.0
INNER_CENTER_OFFSET = 40.0
THICKNESS = 15.0
HOLE_RADIUS = 5.0
HOLE_ARC_RADIUS = 25.0
HOLE_TOP_CENTER = 40.0
HOLE_BOTTOM_CENTER = -40.0
HOLE_COUNT_ON_ARC = 5

part = s3d.extrude("Part", s3d.slot(2 * (OUTER_CENTER_OFFSET + OUTER_RADIUS), 2 * OUTER_RADIUS), THICKNESS)
part = s3d.at(part, rz=90)
opening = s3d.extrude("Opening", s3d.slot(2 * (INNER_CENTER_OFFSET + INNER_RADIUS), 2 * INNER_RADIUS), THICKNESS)
opening = s3d.at(opening, rz=90)
s3d.cut(part, opening)
s3d.hole(part, 2 * HOLE_RADIUS, on=s3d.ring(HOLE_COUNT_ON_ARC, HOLE_ARC_RADIUS, start=0, angle=180, on=s3d.Frame((0, HOLE_TOP_CENTER, 0))))
s3d.hole(part, 2 * HOLE_RADIUS, on=s3d.ring(HOLE_COUNT_ON_ARC, HOLE_ARC_RADIUS, start=180, angle=180, on=s3d.Frame((0, HOLE_BOTTOM_CENTER, 0))))
s3d.hole(part, 2 * HOLE_RADIUS, on=[(-HOLE_ARC_RADIUS, 20.0), (HOLE_ARC_RADIUS, 20.0), (-HOLE_ARC_RADIUS, 0.0), (HOLE_ARC_RADIUS, 0.0), (-HOLE_ARC_RADIUS, -20.0), (HOLE_ARC_RADIUS, -20.0)])