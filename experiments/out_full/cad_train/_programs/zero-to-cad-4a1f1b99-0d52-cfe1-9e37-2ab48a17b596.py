import sand3d as s3d
import math

OUTER_RADIUS = 45
INNER_RADIUS = 30
FRAME_THICKNESS = OUTER_RADIUS - INNER_RADIUS
AXIAL_LENGTH = 30
CUTOUT_RADIUS = 10
CLEARANCE_HOLE_DIAMETER = 9
CLEARANCE_HOLE_RADIUS = CLEARANCE_HOLE_DIAMETER / 2
HOLE_PATTERN_RADIUS = (INNER_RADIUS + OUTER_RADIUS) / 2
HOLE_COUNT = 5
BEVEL_ANGLE = 30
BEVEL_DISTANCE = 1
SLOT_WIDTH = 3
SLOT_LENGTH = AXIAL_LENGTH / 2

ring = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), AXIAL_LENGTH)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.chamfer(ring, BEVEL_DISTANCE, angle=BEVEL_ANGLE, edges="top bottom")
radial_cut = s3d.at(s3d.cylinder("Radial cutout", CUTOUT_RADIUS * 2, FRAME_THICKNESS * 2), x=0, y=HOLE_PATTERN_RADIUS, z=AXIAL_LENGTH / 2, ry=90)
s3d.cut(ring, radial_cut)
s3d.hole(ring, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))
slot_depth = FRAME_THICKNESS * 1.5
slots = s3d.at(s3d.box("Radial slot", SLOT_WIDTH, slot_depth, SLOT_LENGTH), x=INNER_RADIUS + FRAME_THICKNESS / 2, y=-slot_depth / 2, z=AXIAL_LENGTH / 4)
slot_upper = s3d.at(s3d.copy(s3d.box("Radial slot upper", SLOT_WIDTH, slot_depth, SLOT_LENGTH)), x=INNER_RADIUS + FRAME_THICKNESS / 2, y=-slot_depth / 2, z=3 * AXIAL_LENGTH / 4)
s3d.cut(ring, slots, slot_upper)