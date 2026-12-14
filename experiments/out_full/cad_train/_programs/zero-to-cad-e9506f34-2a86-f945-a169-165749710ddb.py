import sand3d as s3d
import math

PLATE_SIZE = 80.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_OUTER_RADII = [20.0, 30.0, 35.0]
HEX_FLAT_TO_FLAT = 15.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 30.0
CHAMFER_SIZE = 0.5
HEX_DIAMETER = 2 * HEX_FLAT_TO_FLAT / math.sqrt(3)

HALF_PLATE = PLATE_SIZE / 2
plate = s3d.extrude("plate", s3d.poly([(-HALF_PLATE + CHAMFER_SIZE, -HALF_PLATE), (HALF_PLATE - CHAMFER_SIZE, -HALF_PLATE), (HALF_PLATE, -HALF_PLATE + CHAMFER_SIZE), (HALF_PLATE, HALF_PLATE - CHAMFER_SIZE), (HALF_PLATE - CHAMFER_SIZE, HALF_PLATE), (-HALF_PLATE + CHAMFER_SIZE, HALF_PLATE), (-HALF_PLATE, HALF_PLATE - CHAMFER_SIZE), (-HALF_PLATE, -HALF_PLATE + CHAMFER_SIZE)]), PLATE_THICKNESS)
first_rib = s3d.at(s3d.extrude("rib", s3d.circle(2 * RIB_OUTER_RADII[0]), RIB_HEIGHT), z=PLATE_THICKNESS)
second_rib = s3d.at(s3d.extrude("rib", s3d.circle(2 * RIB_OUTER_RADII[1]), RIB_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
third_rib = s3d.at(s3d.extrude("rib", s3d.circle(2 * RIB_OUTER_RADII[2]), RIB_HEIGHT), z=PLATE_THICKNESS + 2 * RIB_HEIGHT)
s3d.join(plate, first_rib, second_rib, third_rib)
hex_cutter = s3d.extrude("hex cutter", s3d.polygon(6, HEX_DIAMETER), PLATE_THICKNESS + 3 * RIB_HEIGHT)
s3d.cut(plate, hex_cutter)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(8, HOLE_PATTERN_RADIUS))