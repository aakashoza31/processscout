import sand3d as s3d

PLATE_WIDTH = 85.0
PLATE_DEPTH = 55.0
PLATE_THICKNESS = 0.4
RAISED_HEIGHT = 0.4

# Rounded source coordinates for the left-hand raised outline, reflected for the right side.
outline = [
    (-5.53, 19.38),
    (-16.46, 2.29),
    s3d.tangent_arc((-16.81, 0.72)),
    (-16.45, -2.18),
    (-21.97, -16.04),
    (-19.81, -16.04),
    (-14.40, -2.44),
    (-14.83, 0.97),
    s3d.tangent_arc((-14.77, 1.21)),
    (-4.39, 17.46),
    s3d.tangent_arc((-5.53, 19.38)),
]
plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
left_relief = s3d.extrude("left_relief", s3d.poly(outline), RAISED_HEIGHT, on=plate.face("top"))
right_relief = s3d.transform(s3d.copy(left_relief), mirror="x")
s3d.join(plate, left_relief, right_relief)