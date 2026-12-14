import sand3d as s3d
import math

MAX_DIMENSION = 100.0
DISC_DIAMETER = 80.0
THICKNESS = 8.0
CENTRAL_HOLE_DIAMETER = 12.0
START_RADIUS = 20.0
RING_SPACING = 12.0
NUMBER_OF_RINGS = 3
SLOTS_PER_RING = 12
SLOT_WIDTH = 4.0
SLOT_LENGTH = 8.0
FILLET_RADIUS = 2.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_COUNT = 6
MOUNTING_HOLE_PATTERN_RADIUS = 30.0


def slot_ring(radius):
    slots = s3d.at(
        s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS),
        on=s3d.ring(SLOTS_PER_RING, radius),
        z=0,
    )
    return slots


disc = s3d.cylinder("disc", DISC_DIAMETER, THICKNESS)
s3d.hole(disc, CENTRAL_HOLE_DIAMETER)
s3d.fillet(disc, FILLET_RADIUS, edges="top bottom")

slots = [slot_ring(START_RADIUS + i * RING_SPACING) for i in range(NUMBER_OF_RINGS)]
s3d.cut(disc, *slots)
s3d.hole(disc, MOUNTING_HOLE_DIAMETER, on=s3d.ring(MOUNTING_HOLE_COUNT, MOUNTING_HOLE_PATTERN_RADIUS))