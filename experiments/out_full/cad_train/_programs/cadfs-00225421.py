import sand3d as s3d

PART_WIDTH = 54.0
PART_LENGTH = 40.0
BACK_HEIGHT = 25.0
PLATE_THICKNESS = 6.0
FILLET_RADIUS = 4.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 25.0

bracket = s3d.extrude("L_bracket", s3d.poly([
    (0, 0),
    (PART_LENGTH - FILLET_RADIUS, 0),
    s3d.arc(center=(PART_LENGTH - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (PART_LENGTH, PLATE_THICKNESS),
    (PLATE_THICKNESS + FILLET_RADIUS, PLATE_THICKNESS),
    s3d.arc(center=(PLATE_THICKNESS + FILLET_RADIUS, PLATE_THICKNESS + FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=-180),
    (PLATE_THICKNESS, BACK_HEIGHT),
    (0, BACK_HEIGHT),
]), PART_WIDTH)
bracket = s3d.at(bracket, x=-PART_LENGTH / 2, y=-BACK_HEIGHT / 2)

s3d.hole(bracket, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[
    s3d.Frame((-12, 0, 16), normal=(0, 1, 0), up=(0, 0, 1)),
    s3d.Frame((26, 0, 16), normal=(0, 1, 0), up=(0, 0, 1)),
])
s3d.hole(bracket, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[
    s3d.Frame((5, 0, 8), normal=(0, 1, 0), up=(0, 0, 1)),
    s3d.Frame((5, 0, 46), normal=(0, 1, 0), up=(0, 0, 1)),
])