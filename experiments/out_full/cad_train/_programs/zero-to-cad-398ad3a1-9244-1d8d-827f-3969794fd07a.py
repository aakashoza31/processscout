import sand3d as s3d

FLANGE_WIDTH = 40.0
FLANGE_HEIGHT = 60.0
LEG_LENGTH = 50.0
THICKNESS = 6.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_OFFSET_Y = 20.0
HOLE_CLEARANCE = 4.5
HOLE_GRID_SPACING = 16.0
CORNER_FILLET = 2.0

body = s3d.extrude("Bracket", s3d.poly([
    (-45, -30),
    (43, -30),
    s3d.arc(center=(43, -28), r=CORNER_FILLET, start=-90, end=0),
    (45, 8),
    s3d.arc(center=(43, 8), r=CORNER_FILLET, start=0, end=90),
    (-5, 10),
    (-5, 28),
    s3d.arc(center=(-7, 28), r=CORNER_FILLET, start=0, end=90),
    (-43, 30),
    s3d.arc(center=(-43, 28), r=CORNER_FILLET, start=90, end=180),
    (-45, -30),
]), THICKNESS)
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=THICKNESS,
           on=s3d.Frame((-25, -5, THICKNESS)))
s3d.hole(body, HOLE_CLEARANCE,
         on=s3d.grid(2, 2, HOLE_GRID_SPACING, HOLE_GRID_SPACING).move(x=-12, y=-22))