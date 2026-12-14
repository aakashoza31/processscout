import sand3d as s3d

OUTER_WIDTH = 40.5
OUTER_HEIGHT = 30.0
INNER_WIDTH = 25.0
INNER_HEIGHT = 16.0
NOTCH_RADIUS = 3.25
THICKNESS = 4.0
EXTRUDE_OFFSET = 25.0

part = s3d.extrude("Part", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), THICKNESS)
opening = s3d.at(s3d.extrude("Opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT), THICKNESS * 2), y=2.9, z=-THICKNESS / 2)
s3d.cut(part, opening)
s3d.hole(part, NOTCH_RADIUS * 2, on=[(-OUTER_WIDTH / 2, 0.75), (OUTER_WIDTH / 2, 0.75)])