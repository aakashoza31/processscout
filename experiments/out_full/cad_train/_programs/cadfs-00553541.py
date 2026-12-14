import sand3d as s3d

PLATE_LENGTH = 2000.0
PLATE_WIDTH = 1000.0
PLATE_THICKNESS = 25.0
LEG_WIDTH = 100.0
LEG_LENGTH = 700.0
HOLE_DIAMETER = 50.0

# Leg centres relative to the plate centre; source placements rounded to 0.01 mm.
LEG_POSITIONS = [(-900.0, -392.71), (-900.0, 407.29), (900.0, -392.71), (900.0, 407.29)]
# Hole centres up from each foot, at the source's three 200 mm-spaced heights.
HOLE_CENTRES = [(0, 0, 175.0), (0, 0, 375.0), (0, 0, 575.0)]


def leg(x, y):
    part = s3d.box("leg", LEG_WIDTH, LEG_WIDTH, LEG_LENGTH)
    s3d.hole(part, HOLE_DIAMETER, on=[s3d.Frame(point, normal=(0, 1, 0)) for point in HOLE_CENTRES])
    return s3d.at(part, x=x, y=y)

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
plate = s3d.at(plate, z=675)
legs = [leg(*LEG_POSITIONS[0]), leg(*LEG_POSITIONS[1]), leg(*LEG_POSITIONS[2]), leg(*LEG_POSITIONS[3])]
s3d.join(plate, legs)