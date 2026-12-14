import sand3d as s3d
import math

OUTER_RADIUS = 40.0
TUBE_LENGTH = 80.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
HOLE_DIAMETER = 5.0
NUM_HOLES = 6
CHAMFER_DISTANCE = 0.8

body = s3d.cylinder("Tube", 2 * OUTER_RADIUS, TUBE_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.cylinder("Rib", 2 * (OUTER_RADIUS + RIB_HEIGHT), RIB_WIDTH)
rib = s3d.at(rib, z=TUBE_LENGTH - RIB_WIDTH)
rib_inner = s3d.at(s3d.cylinder("Rib inner cutter", 2 * OUTER_RADIUS, RIB_WIDTH), z=TUBE_LENGTH - RIB_WIDTH)
s3d.cut(rib, rib_inner)
s3d.join(body, rib)
hole_depth = 2 * WALL_THICKNESS + 0.1 + WALL_THICKNESS
hole_radius = OUTER_RADIUS - WALL_THICKNESS / 2 + hole_depth / 2
hole_tool = s3d.cylinder("Radial hole tool", HOLE_DIAMETER, hole_depth)
hole_tool = s3d.at(hole_tool, z=-hole_depth / 2)
hole_tool = s3d.at(hole_tool, on=s3d.ring(NUM_HOLES, hole_radius).move(z=1).turn(ry=90))
s3d.cut(body, hole_tool)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
