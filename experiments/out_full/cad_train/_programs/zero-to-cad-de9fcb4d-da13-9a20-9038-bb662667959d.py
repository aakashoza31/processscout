import sand3d as s3d
import math

BLOCK_LENGTH = 70.0
BLOCK_WIDTH = 50.0
BLOCK_THICKNESS = 12.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
PAD_DIAMETER = 20.0
PAD_HEIGHT = 6.0
CLEARANCE_HOLE_DIAMETER = 4.0
HOLE_PATTERN_RADIUS = 18.0
CORNER_HOLE_OFFSET = 8.0
CBORE_RADIUS = 3.0
CBORE_OUTER_RADIUS = 5.0
CBORE_DEPTH = 3.0
FILLET_RADIUS = 3.0
TOP_CHAMFER = 0.8
PAD_CHAMFER = 0.4

base = s3d.box("base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.pocket(base, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=2.0, on=base.face("top"))
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT), z=BLOCK_THICKNESS)
s3d.chamfer(base, TOP_CHAMFER, edges="top", angle=30)
s3d.chamfer(pad, PAD_CHAMFER, edges="top", angle=30)
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(6, HOLE_PATTERN_RADIUS))
s3d.hole(base, CLEARANCE_HOLE_DIAMETER)
s3d.hole(pad, CLEARANCE_HOLE_DIAMETER)
corner_x = BLOCK_LENGTH / 2 - CORNER_HOLE_OFFSET
corner_y = BLOCK_WIDTH / 2 - CORNER_HOLE_OFFSET
corners = s3d.grid(2, 2, 2 * corner_x, 2 * corner_y)
s3d.hole(base, CBORE_RADIUS, on=corners, cbore=(CBORE_OUTER_RADIUS, CBORE_DEPTH))