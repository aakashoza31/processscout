import sand3d as s3d
import math

COUPLER_HEIGHT = 40
OUTER_DIAMETER = 60
HOLE_DIAMETER = 20
RIB_COUNT = 8
RIB_WIDTH = 5
RIB_THICKNESS = 4
RIB_HEIGHT = COUPLER_HEIGHT * 0.8
CHAMFER_DIST = 2
OVERLAP = 0.1

outer_radius = OUTER_DIAMETER / 2
inner_radius = HOLE_DIAMETER / 2
base = s3d.revolve("Coupler", [(outer_radius, 0), (outer_radius, COUPLER_HEIGHT - CHAMFER_DIST), (outer_radius - CHAMFER_DIST, COUPLER_HEIGHT), (inner_radius + CHAMFER_DIST, COUPLER_HEIGHT), (inner_radius, COUPLER_HEIGHT - CHAMFER_DIST), (inner_radius, 0)])
rib_radius = outer_radius - RIB_THICKNESS / 2 + OVERLAP
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, rib_radius, start=-math.degrees(math.atan((RIB_WIDTH / 2) / rib_radius))))
s3d.join(base, ribs)