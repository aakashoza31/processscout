import sand3d as s3d
import math

BRACKET_LENGTH = 60
BRACKET_HEIGHT = 30
BRACKET_THICKNESS = 6
HINGE_PIN_DIAMETER = 8
CLEARANCE = 0.2
HINGE_OFFSET = 5
RIB_WIDTH = 5
RIB_HEIGHT = 4
FLANGE_WIDTH = 12
FLANGE_TAPER_ANGLE = 10
MOUNTING_HOLE_DIAMETER = 5
MOUNTING_HOLE_PITCH = 20
MOUNTING_HOLE_COUNT = 4
MOUNTING_HOLE_MARGIN = 5
CHAMFER_SIZE = 0.5

hinge_center_y = -BRACKET_HEIGHT / 2 + HINGE_OFFSET + HINGE_PIN_DIAMETER / 2
spacing = BRACKET_HEIGHT / (MOUNTING_HOLE_COUNT + 1)
taper_inset = FLANGE_WIDTH * math.tan(math.radians(FLANGE_TAPER_ANGLE))
box_center_y = FLANGE_WIDTH / 2 - CHAMFER_SIZE / 2

base = s3d.at(s3d.box("Bracket", BRACKET_LENGTH, BRACKET_HEIGHT, BRACKET_THICKNESS), y=-box_center_y)
s3d.hole(base, HINGE_PIN_DIAMETER + CLEARANCE, on=(0, hinge_center_y - box_center_y, BRACKET_THICKNESS / 2))
s3d.chamfer(base, CHAMFER_SIZE)

for i in range(MOUNTING_HOLE_COUNT):
    y = -BRACKET_HEIGHT / 2 + (i + 1) * spacing - box_center_y
    rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), y=y, z=BRACKET_THICKNESS - RIB_HEIGHT / 2)
    s3d.join(base, rib)

flange_profile = s3d.rect(BRACKET_LENGTH, BRACKET_THICKNESS)
flange = s3d.extrude("Flange", flange_profile, FLANGE_WIDTH, taper=FLANGE_TAPER_ANGLE)
flange = s3d.at(flange, rx=-90, y=BRACKET_HEIGHT / 2 - CHAMFER_SIZE - box_center_y, z=BRACKET_THICKNESS / 2)
s3d.join(base, flange)