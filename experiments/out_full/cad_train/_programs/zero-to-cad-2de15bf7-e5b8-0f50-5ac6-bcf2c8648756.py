import sand3d as s3d
import math

INNER_DIAMETER = 56.0
WALL_THICKNESS = 3.0
COLLAR_HEIGHT = 15.0
HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 0.8
RIB_THICKNESS = 1.0
RIB_HEIGHT = 8.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_COUNTERBORE_DIAMETER = 8.0
SET_SCREW_COUNTERBORE_DEPTH = 3.0

inner_radius = INNER_DIAMETER / 2
outer_radius = inner_radius + WALL_THICKNESS
rib_radius = inner_radius + RIB_THICKNESS
rib_bottom = (COLLAR_HEIGHT - RIB_HEIGHT) / 2
screw_radius = outer_radius - WALL_THICKNESS / 2
screw_x = screw_radius * math.cos(math.radians(45.0))
screw_y = screw_radius * math.sin(math.radians(45.0))
hole_radius = inner_radius + WALL_THICKNESS / 2

collar = s3d.revolve("collar", [(inner_radius + CHAMFER_SIZE, 0), (outer_radius - CHAMFER_SIZE, 0), (outer_radius, CHAMFER_SIZE), (outer_radius, COLLAR_HEIGHT - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, COLLAR_HEIGHT), (inner_radius + CHAMFER_SIZE, COLLAR_HEIGHT), (inner_radius, COLLAR_HEIGHT - CHAMFER_SIZE), (inner_radius, CHAMFER_SIZE)])
rib = s3d.at(s3d.cylinder("internal rib", rib_radius * 2, RIB_HEIGHT), z=rib_bottom)
s3d.join(collar, rib)
s3d.hole(collar, SET_SCREW_DIAMETER, depth=WALL_THICKNESS, on=(screw_x, screw_y), cbore=(SET_SCREW_COUNTERBORE_DIAMETER, SET_SCREW_COUNTERBORE_DEPTH))
s3d.hole(collar, HOLE_DIAMETER, on=s3d.ring(4, hole_radius))