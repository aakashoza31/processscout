import sand3d as s3d
import math
HEIGHT = 80.0
BOTTOM_RADIUS_OUTER = 20.0
TOP_RADIUS_OUTER = 30.0
WALL_THICKNESS = 3.0
CHAMFER_SIZE = 1.0
THREAD_HOLE_DIAMETER = 6.0
RIB_COUNT = 8
RIB_RADIUS = 1.5
RIB_THICKNESS = 5.0

slope = (TOP_RADIUS_OUTER - BOTTOM_RADIUS_OUTER) / HEIGHT
radial_wall_offset = WALL_THICKNESS * (1 + slope ** 2) ** 0.5
inner_bottom_radius = BOTTOM_RADIUS_OUTER + slope * WALL_THICKNESS - radial_wall_offset
inner_top_radius = BOTTOM_RADIUS_OUTER + slope * (HEIGHT - WALL_THICKNESS) - radial_wall_offset
body = s3d.revolve("Lofted shell", [(BOTTOM_RADIUS_OUTER, 0), (TOP_RADIUS_OUTER, HEIGHT), (inner_top_radius, HEIGHT - WALL_THICKNESS), (inner_bottom_radius, WALL_THICKNESS)])
ribs = s3d.at(s3d.cylinder("rib", 2 * RIB_RADIUS, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, BOTTOM_RADIUS_OUTER + WALL_THICKNESS + RIB_THICKNESS / 2), z=HEIGHT / 2)
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_SIZE, angle=math.degrees(0.5))