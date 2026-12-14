import sand3d as s3d
import math

HEIGHT = 95.0
OUTER_RADIUS_BOTTOM = 40.0
OUTER_RADIUS_TOP = 15.0
WALL_THICKNESS = 2.0

slope = (OUTER_RADIUS_BOTTOM - OUTER_RADIUS_TOP) / HEIGHT
normal_offset = WALL_THICKNESS * math.sqrt(1.0 + slope * slope)
inner_radius_bottom = OUTER_RADIUS_BOTTOM - normal_offset
inner_radius_top = OUTER_RADIUS_TOP - normal_offset

profile = [(inner_radius_bottom, 0.0), (OUTER_RADIUS_BOTTOM, 0.0), (OUTER_RADIUS_TOP, HEIGHT), (inner_radius_top, HEIGHT)]
s3d.revolve("LoftedShell", profile)