import sand3d as s3d

PLATE_WIDTH = 127.0
PLATE_HEIGHT = 76.2
PLATE_THICKNESS = 6.35

# Hole centres and diameters in the plate-centred frame, rounded to 0.01 mm.
HOLES = [
    (50.8, 25.4, 6.35),
    (-50.8, 25.4, 6.35),
    (31.47, 18.61, 7.54),
    (43.32, 15.56, 5.38),
    (17.67, 22.30, 5.07),
]

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
for x, y, diameter in HOLES:
    s3d.hole(plate, diameter, on=(x, y))