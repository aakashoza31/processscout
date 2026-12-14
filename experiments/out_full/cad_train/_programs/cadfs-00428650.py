import sand3d as s3d

BAR_LENGTH = 711.2
BAR_WIDTH = 50.8
BAR_HEIGHT = 50.8
HOLE_OUTER_X = 317.5
HOLE_INNER_X = 292.1
HOLE_LOWER_Z = 17.78
HOLE_UPPER_Z = 33.02

bar = s3d.box("Bar", BAR_LENGTH, BAR_WIDTH, BAR_HEIGHT)
opening = s3d.extrude("Opening", s3d.rect(HOLE_OUTER_X - HOLE_INNER_X, HOLE_UPPER_Z - HOLE_LOWER_Z), BAR_WIDTH + 4)
opening = s3d.at(opening, y=BAR_WIDTH / 2 + 2, z=HOLE_LOWER_Z, rx=90)
openings = s3d.at(opening, on=s3d.grid(2, 1, (HOLE_OUTER_X + HOLE_INNER_X)))
s3d.cut(bar, openings)