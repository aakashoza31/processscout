import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 3.0
RIB_OFFSET = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 40.0
HOLE_EDGE_MARGIN = 10.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 0.8
COUNTERSINK_FACTOR = 1.5
COUNTERSINK_ANGLE = 90.0

cutout = s3d.rect(PLATE_LENGTH * 0.4, PLATE_WIDTH * 0.4)
plate = s3d.extrude("Parametric plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.cut(plate, s3d.extrude("cutout tool", cutout, PLATE_THICKNESS))
outer_rib = s3d.extrude("outer rib", s3d.rect(PLATE_LENGTH - 2 * RIB_OFFSET, PLATE_WIDTH - 2 * RIB_OFFSET), RIB_HEIGHT)
outer_opening = s3d.extrude("outer opening tool", s3d.rect(PLATE_LENGTH - 2 * RIB_OFFSET - 2 * RIB_WIDTH, PLATE_WIDTH - 2 * RIB_OFFSET - 2 * RIB_WIDTH), RIB_HEIGHT)
s3d.cut(outer_rib, outer_opening)
s3d.at(outer_rib, z=PLATE_THICKNESS)
s3d.join(plate, outer_rib)
long_rib = s3d.at(s3d.extrude("long stiffening rib", s3d.rect(PLATE_LENGTH * 0.8, RIB_WIDTH), RIB_HEIGHT), z=PLATE_THICKNESS)
short_rib = s3d.at(s3d.extrude("short stiffening rib", s3d.rect(RIB_WIDTH, PLATE_WIDTH * 0.8), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, long_rib, short_rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING), csk=(HOLE_DIAMETER * COUNTERSINK_FACTOR, COUNTERSINK_ANGLE))
s3d.soften(plate, FILLET_RADIUS, angle=20)