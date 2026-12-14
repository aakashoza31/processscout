import sand3d as s3d
import math

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
OVERALL_DEPTH = 20.0
DRAFT_ANGLE_DEG = 5.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 5.0
NUM_HOLES_X = 3
NUM_HOLES_Y = 2
HOLE_SPACING_X = 25.0
HOLE_SPACING_Y = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0
LIP_THICKNESS = 3.0
LIP_WIDTH = OVERALL_WIDTH
LIP_HEIGHT = 5.0

base = s3d.extrude("base", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT), OVERALL_DEPTH, taper=DRAFT_ANGLE_DEG)
inner_bottom_z = WALL_THICKNESS
inner_top_z = OVERALL_DEPTH - WALL_THICKNESS
inner = s3d.at(s3d.extrude("cavity", s3d.rect(OVERALL_WIDTH - 2 * WALL_THICKNESS, OVERALL_HEIGHT - 2 * WALL_THICKNESS), inner_top_z - inner_bottom_z, taper=DRAFT_ANGLE_DEG), z=inner_bottom_z)
s3d.cut(base, inner)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(3, 1, RIB_SPACING), z=OVERALL_DEPTH - WALL_THICKNESS - RIB_HEIGHT)
s3d.join(base, ribs)
lip = s3d.at(s3d.extrude("lip", s3d.rect(LIP_WIDTH, LIP_HEIGHT, chamfer=LIP_THICKNESS / 2), LIP_THICKNESS), y=-(OVERALL_HEIGHT / 2 - LIP_HEIGHT / 2))
s3d.join(base, lip)