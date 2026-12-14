import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
HINGE_PIN_DIAMETER = 6.0
HINGE_PIN_OFFSET = 20.0
FLANGE_LENGTH = 30.0
FLANGE_WIDTH = 50.0
FLANGE_THICKNESS = 6.0
MOUNTING_HOLE_DIAMETER = 3.2
HOLE_SPACING = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 15.0
CHAMFER_DISTANCE = 0.5
BASE_INNER_LENGTH = BRACKET_LENGTH - 10.0
BASE_INNER_WIDTH = BRACKET_WIDTH - 20.0
FLANGE_INNER_LENGTH = FLANGE_LENGTH - 8.0
FLANGE_INNER_WIDTH = FLANGE_WIDTH - 12.0
FLANGE_CENTER_Y = BRACKET_WIDTH / 2.0 + FLANGE_WIDTH / 2.0
RIB_CENTER_Y = -BRACKET_WIDTH / 2.0 + RIB_WIDTH / 2.0

def make_ring(name, length, width, inner_length, inner_width, thickness, center_y):
    ring = s3d.at(s3d.extrude(name, s3d.rect(length, width), thickness), y=center_y)
    s3d.pocket(ring, s3d.rect(inner_length, inner_width), depth=thickness, on=ring.face("top").move(y=center_y))
    return ring

base = make_ring("Bracket base", BRACKET_LENGTH, BRACKET_WIDTH, BASE_INNER_LENGTH, BASE_INNER_WIDTH, BRACKET_THICKNESS, 0)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, BRACKET_THICKNESS), on=s3d.grid(2, 1, BRACKET_LENGTH / 2.0), y=RIB_CENTER_Y)
flange = make_ring("Flange", FLANGE_LENGTH, FLANGE_WIDTH, FLANGE_INNER_LENGTH, FLANGE_INNER_WIDTH, FLANGE_THICKNESS, FLANGE_CENTER_Y)
s3d.join(base, ribs, flange)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top bottom")