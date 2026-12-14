import sand3d as s3d

WIDTH = 146
HEIGHT = 74
SIDE_HEIGHT = 47
BOTTOM_INSET = 2.5
BOTTOM_STEP_HEIGHT = 4.25
CORNER_RADIUS = 27
PLATE_THICKNESS = 3
SMALL_X0 = 15
SMALL_X1 = 35.5
SMALL_Y0 = 40
SMALL_Y1 = 52.6
LARGE_X0 = 48
LARGE_X1 = 133.5
LARGE_Y0 = 11.5
LARGE_Y1 = 57
HOLE_X = 73
HOLE_Y = 66.5
HOLE_RADIUS = 2

plate = s3d.extrude("Plate", s3d.poly([
    (-70.5, -37), (70.5, -37), (73, -37), (73, 10),
    s3d.arc(center=(46, 10), r=27, start=0, end=90),
    (46, 37), (-46, 37),
    s3d.arc(center=(-46, 10), r=27, start=90, end=180),
    (-73, 10), (-73, -32.75), (-73, -37), (-70.5, -37)
]), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(SMALL_X1 - SMALL_X0, SMALL_Y1 - SMALL_Y0), on=s3d.Frame(( (SMALL_X0 + SMALL_X1) / 2 - WIDTH / 2, (SMALL_Y0 + SMALL_Y1) / 2 - HEIGHT / 2, PLATE_THICKNESS)))
s3d.pocket(plate, s3d.rect(LARGE_X1 - LARGE_X0, LARGE_Y1 - LARGE_Y0), on=s3d.Frame(((LARGE_X0 + LARGE_X1) / 2 - WIDTH / 2, (LARGE_Y0 + LARGE_Y1) / 2 - HEIGHT / 2, PLATE_THICKNESS)))
s3d.hole(plate, HOLE_RADIUS * 2, on=(HOLE_X - WIDTH / 2, HOLE_Y - HEIGHT / 2))