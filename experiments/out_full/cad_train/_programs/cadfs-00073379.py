import sand3d as s3d
import math

OUTER_RADIUS = 110.0
STRAIGHT_HALF_WIDTH = math.sqrt(OUTER_RADIUS**2 - 90.0**2)
STRAIGHT_HALF_HEIGHT = 90.0
PLATE_THICKNESS = 3.0
PLATE_OFFSET = 25.0
HOLE_DIAMETER = 7.0
SQUARE_HALF_SIZE = 15.0

plate = s3d.extrude("Plate", s3d.poly([(-STRAIGHT_HALF_WIDTH, -STRAIGHT_HALF_HEIGHT), (STRAIGHT_HALF_WIDTH, -STRAIGHT_HALF_HEIGHT), s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=-math.degrees(math.asin(STRAIGHT_HALF_HEIGHT / OUTER_RADIUS)), end=math.degrees(math.asin(STRAIGHT_HALF_HEIGHT / OUTER_RADIUS))), (-STRAIGHT_HALF_WIDTH, STRAIGHT_HALF_HEIGHT), s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=180-math.degrees(math.asin(STRAIGHT_HALF_HEIGHT / OUTER_RADIUS)), end=180+math.degrees(math.asin(STRAIGHT_HALF_HEIGHT / OUTER_RADIUS)))]), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(-98.0, 0.0))
s3d.hole(plate, HOLE_DIAMETER, on=(-103.0, 20.0))
s3d.hole(plate, HOLE_DIAMETER, on=(-103.0, -20.0))
s3d.hole(plate, HOLE_DIAMETER, on=(-90.0, 45.0))
s3d.hole(plate, HOLE_DIAMETER, on=(-90.0, -45.0))
s3d.hole(plate, HOLE_DIAMETER, on=(-90.0, 50.0))
s3d.hole(plate, HOLE_DIAMETER, on=(-90.0, -50.0))
s3d.hole(plate, HOLE_DIAMETER, on=(98.0, 0.0))
s3d.hole(plate, HOLE_DIAMETER, on=(103.0, 20.0))
s3d.hole(plate, HOLE_DIAMETER, on=(103.0, -20.0))
s3d.hole(plate, HOLE_DIAMETER, on=(90.0, 45.0))
s3d.hole(plate, HOLE_DIAMETER, on=(90.0, -45.0))
s3d.hole(plate, HOLE_DIAMETER, on=(90.0, 50.0))
s3d.hole(plate, HOLE_DIAMETER, on=(90.0, -50.0))
s3d.pocket(plate, s3d.rect(2 * SQUARE_HALF_SIZE, 2 * SQUARE_HALF_SIZE), depth=PLATE_THICKNESS, on=plate.face("top"))