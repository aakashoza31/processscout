import sand3d as s3d
LENGTH = 820
HEIGHT = 160
THICKNESS = 80
EXTRUDE_OFFSET = 25
HOLE_RADIUS = 7
HOLE_POSITIONS = [-260, -160, 0, 160]

part = s3d.extrude("Part", s3d.rect(LENGTH, HEIGHT), THICKNESS)
part = s3d.at(part, y=EXTRUDE_OFFSET + THICKNESS / 2, rx=90)
s3d.hole(part, HOLE_RADIUS * 2, on=[(x, 0) for x in HOLE_POSITIONS])