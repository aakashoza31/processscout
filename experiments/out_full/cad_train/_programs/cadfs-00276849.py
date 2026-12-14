import sand3d as s3d
LENGTH = 130.0
WIDTH = 40.0
THICKNESS = 10.0
LARGE_CORNER_RADIUS = 17.5
CORNER_RADIUS = 5.0
HOLE_RADIUS = 12.5
GROOVE_RADIUS = 3.5
GROOVE_START_Y = 3.0
GROOVE_END_Y = 24.0
GROOVE_COUNT = 4
GROOVE_SPACING = 24.0
FIRST_GROOVE_X = 44.0
plate = s3d.extrude("ParametricPlate", s3d.poly([
    s3d.arc(center=(LARGE_CORNER_RADIUS, LARGE_CORNER_RADIUS), r=LARGE_CORNER_RADIUS, start=180, end=270),
    (LENGTH - CORNER_RADIUS, 0),
    s3d.arc(center=(LENGTH - CORNER_RADIUS, CORNER_RADIUS), r=CORNER_RADIUS, start=270, end=360),
    (LENGTH, WIDTH - CORNER_RADIUS),
    s3d.arc(center=(LENGTH - CORNER_RADIUS, WIDTH - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (CORNER_RADIUS, WIDTH),
    s3d.arc(center=(CORNER_RADIUS, WIDTH - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
]), THICKNESS)
plate = s3d.at(plate, x=-LENGTH / 2, y=-WIDTH / 2)
s3d.hole(plate, HOLE_RADIUS * 2, on=(-LENGTH / 2 + LARGE_CORNER_RADIUS, -WIDTH / 2 + LARGE_CORNER_RADIUS))
groove_length = GROOVE_END_Y - GROOVE_START_Y
grooves = s3d.cylinder("groove cutter", GROOVE_RADIUS * 2, groove_length)
grooves = s3d.at(grooves, rx=90, x=FIRST_GROOVE_X + (GROOVE_COUNT - 1) * GROOVE_SPACING / 2 - LENGTH / 2, y=(GROOVE_START_Y + GROOVE_END_Y) / 2 - WIDTH / 2, z=THICKNESS)
s3d.cut(plate, s3d.at(grooves, on=s3d.grid(GROOVE_COUNT, 1, GROOVE_SPACING)))