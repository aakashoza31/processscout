import sand3d as s3d
import math

HEIGHT = 76.2
BOTTOM_RADIUS = 76.2
TOP_RADIUS = 25.4
WALL_THICKNESS = 6.35

radius_slope = (BOTTOM_RADIUS - TOP_RADIUS) / HEIGHT
normal_factor = math.sqrt(1 + radius_slope * radius_slope)
inner_bottom_radius = BOTTOM_RADIUS - WALL_THICKNESS * normal_factor
inner_top_radius = TOP_RADIUS - WALL_THICKNESS * normal_factor
outer = s3d.cone("HollowConicalShell", 2 * BOTTOM_RADIUS, HEIGHT, d2=2 * TOP_RADIUS)
inner = s3d.cone("inner", 2 * inner_bottom_radius, HEIGHT, d2=2 * inner_top_radius)
s3d.cut(outer, inner)