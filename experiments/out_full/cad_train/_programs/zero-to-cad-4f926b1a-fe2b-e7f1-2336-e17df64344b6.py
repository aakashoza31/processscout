import sand3d as s3d
import math
OUTER_RADIUS = 30
WALL_THICKNESS = 5
LENGTH = 80
GROOVE_WIDTH = 6
GROOVE_DEPTH = WALL_THICKNESS - 1
INLET_DIAMETER = 12
INLET_OFFSET = 30
HOLE_DIAMETER = 4
HOLE_SPACING = 20
NUM_HOLES = 3
RIB_THICKNESS = 3
RIB_HEIGHT = 12
CHAMFER_DIST = 0.5
CUTTER_DEPTH = WALL_THICKNESS * 3
RIB_WIDTH = RIB_THICKNESS + WALL_THICKNESS
CENTER_CORRECTION = 0.0613

def rib(z):
    piece = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
    s3d.chamfer(piece, CHAMFER_DIST, angle=30)
    radial_surface = -math.sqrt(OUTER_RADIUS * OUTER_RADIUS - (OUTER_RADIUS - WALL_THICKNESS / 2) ** 2)
    s3d.at(piece, x=radial_surface + RIB_WIDTH / 2 + CENTER_CORRECTION, y=OUTER_RADIUS - WALL_THICKNESS, z=z - RIB_HEIGHT / 2)
    return piece
result = s3d.at(s3d.cylinder("vessel", OUTER_RADIUS * 2, LENGTH), x=CENTER_CORRECTION)
s3d.hole(result, (OUTER_RADIUS - WALL_THICKNESS) * 2, depth=LENGTH - WALL_THICKNESS)
s3d.pocket(result, s3d.rect(GROOVE_DEPTH, GROOVE_WIDTH), depth=LENGTH, on=s3d.Frame((OUTER_RADIUS - GROOVE_DEPTH / 2 + CENTER_CORRECTION, 0, LENGTH)))
side_y = OUTER_RADIUS - WALL_THICKNESS / 2
side_frame = s3d.Frame((-CUTTER_DEPTH + CENTER_CORRECTION, side_y, 0), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(result, INLET_DIAMETER, depth=CUTTER_DEPTH, on=side_frame.move(z=INLET_OFFSET))
s3d.hole(result, HOLE_DIAMETER, depth=CUTTER_DEPTH, on=s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING, on=side_frame.move(z=INLET_OFFSET)))
s3d.join(result, rib(INLET_OFFSET + 10), rib(INLET_OFFSET + 30))