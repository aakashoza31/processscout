import sand3d as s3d
import math

BASE_WIDTH = 45.0
BASE_DEPTH = 50.0
BASE_HEIGHT = 5.0
RIB_WIDTH = 30.0
RIB_DEPTH = 53.0
RIB_HEIGHT = 3.0
RIB_X = -37.5
RIB_Y = 4.0
PLATE_WIDTH = 120.0
PLATE_DEPTH = 120.0
PLATE_HEIGHT = 7.0
PLATE_BOTTOM = BASE_HEIGHT + RIB_HEIGHT
PLATE_X = -82.5
PLATE_Y = -35.0
PLATE_CHAMFER = 4.0
HOLE_DIAMETER = 5.2
HOLE_SPACING_X = 100.0
HOLE_SPACING_Y = 100.0
HOLE_X = -72.5
HOLE_Y = -25.0

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
rib = s3d.at(rib, x=RIB_X + RIB_WIDTH / 2.0 + BASE_WIDTH / 2.0, y=RIB_Y + RIB_DEPTH / 2.0 - BASE_DEPTH / 2.0, z=BASE_HEIGHT)
s3d.join(base, rib)
plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_HEIGHT, taper=math.degrees(math.atan(PLATE_CHAMFER / PLATE_HEIGHT)))
plate = s3d.at(plate, x=0, y=0, z=PLATE_BOTTOM)
s3d.join(base, plate)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))