import sand3d as s3d
import math

INNER_RADIUS = 30
OUTER_RADIUS_BOTTOM = 45
OUTER_RADIUS_TOP = 55
HEIGHT = 20
FILLET_RADIUS = 2
PAD_WIDTH = 8
PAD_LENGTH = 15
PAD_THICKNESS = 3
NUM_PADS = 6
HOLE_DIAMETER = 6

body = s3d.cone("Ring", OUTER_RADIUS_BOTTOM * 2, HEIGHT, d2=OUTER_RADIUS_TOP * 2)
s3d.hole(body, INNER_RADIUS * 2)
radial_pos = INNER_RADIUS + (OUTER_RADIUS_TOP - INNER_RADIUS) * 0.5
pad_frames = s3d.ring(NUM_PADS, radial_pos).offset(HEIGHT)
pad_tool = s3d.extrude("Pad", s3d.rect(PAD_WIDTH, PAD_LENGTH, r=FILLET_RADIUS), PAD_THICKNESS)
pads = s3d.at(pad_tool, on=pad_frames)
s3d.join(body, pads)
s3d.hole(body, HOLE_DIAMETER, depth=HEIGHT + PAD_THICKNESS + 2, on=pad_frames)