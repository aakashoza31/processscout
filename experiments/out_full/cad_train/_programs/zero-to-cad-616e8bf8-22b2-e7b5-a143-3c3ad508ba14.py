import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
HEIGHT = 20.0
RIB_WIDTH = 5.0
RIB_DEPTH = 3.0
RIB_HEIGHT = HEIGHT * 0.8
RIB_COUNT = 12
TOP_FILLET_RADIUS = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
fillet_start_z = HEIGHT - TOP_FILLET_RADIUS
outer_top_radius = outer_radius - TOP_FILLET_RADIUS
inner_top_radius = inner_radius + TOP_FILLET_RADIUS
profile = [(outer_radius, 0), (outer_radius, fillet_start_z), (outer_top_radius, HEIGHT), (inner_top_radius, HEIGHT), (inner_radius, fillet_start_z), (inner_radius, 0)]
ring = s3d.revolve("Ring", profile)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, outer_radius + RIB_DEPTH / 2), z=0, rz=0)
s3d.join(ring, ribs)