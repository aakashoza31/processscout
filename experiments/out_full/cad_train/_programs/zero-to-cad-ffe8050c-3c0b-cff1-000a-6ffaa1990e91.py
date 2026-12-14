import sand3d as s3d
import math

OUTER_RADIUS = 45.0
INNER_RADIUS = 15.0
PLATE_THICKNESS = 8.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6
RIB_EXTRA_EXTEND = 5.0
RIB_LENGTH = OUTER_RADIUS - INNER_RADIUS + RIB_EXTRA_EXTEND
RIB_EXTRA_HEIGHT = 0.5
HOLE_DIA = 4.0
HOLE_SPACING = 12.0
HOLE_MARGIN = 5.0

plate = s3d.tube("Part", OUTER_RADIUS * 2, INNER_RADIUS * 2, PLATE_THICKNESS)
rib = s3d.extrude("radial rib", s3d.rect(RIB_LENGTH, RIB_THICKNESS), PLATE_THICKNESS + RIB_EXTRA_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, INNER_RADIUS + RIB_LENGTH / 2))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-28,-28))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-28,-16))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-28,-4))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-28,8))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-28,20))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-16,-28))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-16,-16))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-16,20))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-16,32))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-4,-28))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-4,20))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(-4,32))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(8,-28))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(8,20))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(8,32))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(20,-28))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(20,-16))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(20,-4))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(20,8))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(20,20))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(20,32))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(32,-16))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(32,-4))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(32,8))
s3d.hole(plate, HOLE_DIA, depth=PLATE_THICKNESS * 5 / 8, on=(32,20))