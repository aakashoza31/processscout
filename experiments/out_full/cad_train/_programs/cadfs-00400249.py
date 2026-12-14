import sand3d as s3d

PLATE_WIDTH = 50
PLATE_THICKNESS = 3
PLATE_HEIGHT = 150
BARREL_CENTER_X = -5.81
BARREL_OUTER_RADIUS = 6
BARREL_INNER_RADIUS = 3
BARREL_LENGTH = 60
HOLE_DIAMETER = 5
COUNTERSINK_DIAMETER = 10

plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT), x=5.91)
barrel = s3d.at(s3d.cylinder("Barrel", 2 * BARREL_OUTER_RADIUS, BARREL_LENGTH), x=BARREL_CENTER_X - 19.09, z=45)
s3d.join(plate, barrel)
bore = s3d.at(s3d.cylinder("Barrel bore", 2 * BARREL_INNER_RADIUS, BARREL_LENGTH + 2), x=BARREL_CENTER_X - 19.09, z=44)
s3d.cut(plate, bore)

# The three hole centres are the source x/z coordinates shifted by the plate-and-barrel box centre.
HOLE_CENTRES = [
    (19.56, -1.5, 135),
    (-4.09, -1.5, 75),
    (19.56, -1.5, 15),
]
hole_frames = [s3d.Frame(point, normal=(0, -1, 0), up=(0, 0, 1)) for point in HOLE_CENTRES]
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames, csk=(COUNTERSINK_DIAMETER, 90))