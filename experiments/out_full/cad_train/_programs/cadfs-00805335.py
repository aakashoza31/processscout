import sand3d as s3d

PLATE_WIDTH = 140.0
PLATE_HEIGHT = 225.0
PLATE_THICKNESS = 5.0
CORNER_HOLE_DIAMETER = 2.5
SMALL_HOLE_DIAMETER = 2.2
END_HOLE_DIAMETER = 4.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# These named point lists are hole centers in millimetres, recentered from the source sketch; coordinates are rounded to 0.01 mm.
CORNER_HOLE_CENTERS = [(-57.75, -87.25), (-57.75, -12.75), (56.75, -12.75), (56.75, -87.25)]
SMALL_HOLE_CENTERS = [(4.60, 77.40), (25.40, 77.40), (-0.36, 21.70), (-0.36, -5.70), (-20.76, -5.70), (-20.76, 21.70)]
END_HOLE_CENTERS = [(-45.40, 87.40), (3.40, 87.40), (3.40, -9.40), (-45.40, -9.40)]
s3d.hole(plate, CORNER_HOLE_DIAMETER, on=CORNER_HOLE_CENTERS)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=SMALL_HOLE_CENTERS)
s3d.hole(plate, END_HOLE_DIAMETER, on=END_HOLE_CENTERS)