import sand3d as s3d
OUTER_X = 10.0
OUTER_Y = 10.0
INNER_X = 4.64
INNER_Y = 4.22
HEIGHT = 30.0

frame = s3d.rect(OUTER_X, OUTER_Y)
opening = s3d.rect(INNER_X, INNER_Y)
part = s3d.extrude("RectangularTube", frame, HEIGHT)
s3d.pocket(part, opening, depth=HEIGHT, on=part.face("top"))