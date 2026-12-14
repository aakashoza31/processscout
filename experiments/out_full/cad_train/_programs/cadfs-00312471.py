import sand3d as s3d

PLATE_WIDTH = 2000
PLATE_HEIGHT = 2200
PLATE_THICKNESS = 200
HOLE_X = 1500
HOLE_Z = 1950
HOLE_DIAMETER = 100
COLLAR_OUTER_RADIUS = 52
COLLAR_HEIGHT = 25

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
plate = s3d.transform(plate, y=PLATE_THICKNESS, z=PLATE_HEIGHT / 2, rx=90)
hole_frame = s3d.Frame((HOLE_X - PLATE_WIDTH / 2, 0, HOLE_Z), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(plate, HOLE_DIAMETER, on=hole_frame)
collar = s3d.tube("Collar", COLLAR_OUTER_RADIUS * 2, HOLE_DIAMETER, COLLAR_HEIGHT)
collar = s3d.at(collar, on=s3d.Frame((HOLE_X - PLATE_WIDTH / 2, PLATE_THICKNESS, HOLE_Z), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.join(plate, collar)
