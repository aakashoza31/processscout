import sand3d as s3d
import math

BASE_RADIUS = 40.0
TOP_RADIUS = 10.0
CONE_HEIGHT = 70.0
RIB_RADIUS = 1.5
RIB_HEIGHT = 60.0
RIB_COUNT = 12
CHAMFER_DIST = 2.0

cone_slope = (BASE_RADIUS - TOP_RADIUS) / CONE_HEIGHT
slope_length_factor = math.sqrt(1.0 + cone_slope * cone_slope)
chamfer_z = CHAMFER_DIST / slope_length_factor
chamfer_radius = BASE_RADIUS - cone_slope * chamfer_z
bottom_radius = BASE_RADIUS - CHAMFER_DIST

cone = s3d.revolve("cone", [(0, 0), (bottom_radius, 0), (chamfer_radius, chamfer_z), (TOP_RADIUS, CONE_HEIGHT), (0, CONE_HEIGHT)])
rib = s3d.cylinder("rib", 2 * RIB_RADIUS, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, BASE_RADIUS - RIB_RADIUS))
s3d.join(cone, ribs)