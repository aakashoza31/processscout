import sand3d as s3d

PLATE_RADIUS = 54.83
PLATE_THICKNESS = 2
PEG_RADIUS = 5
PEG_HEIGHT = 4
PEG_CENTER_RADIUS = 49.83
OVERLAP = 0.001

# Peg-centre positions from the source, rounded to 0.01 mm.
PEG_CENTERS = [
    (44.13, 23.13),
    (-2.04, -49.79),
    (-42.10, 26.66),
]

plate = s3d.cylinder("Plate", 2 * (PLATE_RADIUS + OVERLAP), PLATE_THICKNESS)
peg = s3d.cylinder("Peg", 2 * PEG_RADIUS, PEG_HEIGHT + OVERLAP)
pegs = s3d.at(peg, on=[s3d.Frame((x, y, PLATE_THICKNESS)) for x, y in PEG_CENTERS])
s3d.join(plate, pegs)
