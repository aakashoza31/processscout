import sand3d as s3d
import math

INNER_RADIUS = 15.0
WALL_THICKNESS = 5.0
HEIGHT = 60.0
TOP_BEVEL = 8.0
CHAMFER = 1.5
RIB_HEIGHT = 20.0
RIB_RADIUS = 8.0

outer_radius = INNER_RADIUS + WALL_THICKNESS
rib_offset = outer_radius - RIB_RADIUS - 1.0
slope_length = math.sqrt(TOP_BEVEL**2 + WALL_THICKNESS**2)
chamfer_slope_point = (INNER_RADIUS + CHAMFER * WALL_THICKNESS / slope_length, HEIGHT - CHAMFER * TOP_BEVEL / slope_length)
chamfer_inner_point = (INNER_RADIUS, HEIGHT - CHAMFER)
socket = s3d.revolve("Socket", [(outer_radius, 0), (outer_radius, HEIGHT - TOP_BEVEL), chamfer_slope_point, chamfer_inner_point, (INNER_RADIUS, 0)])
rib_bottom = RIB_HEIGHT / 2 + CHAMFER
rib = s3d.at(s3d.cylinder("Rib", 2 * RIB_RADIUS, RIB_HEIGHT), x=rib_offset, z=rib_bottom + RIB_HEIGHT / 2)
s3d.join(socket, rib)