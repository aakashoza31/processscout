import sand3d as s3d
import math

OUTER_DIAMETER = 80
INNER_DIAMETER = 60
FLANGE_THICKNESS = 8
LIP_HEIGHT = 3
LIP_EXTENSION = 5
WALL_THICKNESS = 2
COUNTERSINK_DIAMETER = 13
COUNTERSINK_DEPTH = 4
HOLE_DIAMETER = 8
CHAMFER_SIZE = 0.5
GUSSET_WIDTH = 12
GUSSET_HEIGHT = 6

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
total_height = FLANGE_THICKNESS + LIP_HEIGHT
hole_circle_radius = (inner_radius + outer_radius) / 2
outer_d = OUTER_DIAMETER + 2 * LIP_EXTENSION
inner_d = INNER_DIAMETER + 2 * WALL_THICKNESS

flange = s3d.at(s3d.tube("flange", outer_d, inner_d, FLANGE_THICKNESS), x=-0.25)
lip = s3d.at(s3d.cylinder("lip", outer_d, LIP_HEIGHT), x=-0.25, z=FLANGE_THICKNESS)
s3d.join(flange, lip)
gusset = s3d.box("gusset", GUSSET_WIDTH, WALL_THICKNESS, GUSSET_HEIGHT)
gusset = s3d.at(gusset, x=outer_radius - 0.5 - 0.25, z=(FLANGE_THICKNESS - GUSSET_HEIGHT) / 2)
gusset_other = s3d.transform(s3d.copy(gusset), mirror="y")
s3d.join(flange, gusset, gusset_other)
s3d.hole(flange, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_DEPTH), on=s3d.ring(3, hole_circle_radius).move(x=-0.25))