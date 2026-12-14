import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 5.0
DOME_EXTENSION = 2.0
DOME_HEIGHT = 3.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
CHAMFER_DIST = 0.8
TOLERANCE = 0.1

base = s3d.cylinder("Part", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
dome = s3d.at(s3d.cylinder("Dome", INNER_DIAMETER + 2 * DOME_EXTENSION, DOME_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, dome)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS + 1), x=OUTER_DIAMETER / 2 - SLOT_WIDTH / 2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DIST, angle=45)