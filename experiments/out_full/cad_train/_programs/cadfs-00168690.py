import sand3d as s3d
import math

HEIGHT = 65
BOTTOM_RADIUS = 37.5
TOP_RADIUS = 20
WALL_THICKNESS = 2.5

radius_slope = (BOTTOM_RADIUS - TOP_RADIUS) / HEIGHT
normal_offset = WALL_THICKNESS * math.sqrt(1 + radius_slope * radius_slope)
inner_bottom_radius = BOTTOM_RADIUS - normal_offset
inner_top_radius = TOP_RADIUS - normal_offset

outer = s3d.extrude("LoftedShell outer", s3d.circle(2 * BOTTOM_RADIUS), HEIGHT, taper=math.degrees(math.atan(radius_slope)))
inner = s3d.extrude("LoftedShell inner", s3d.circle(2 * inner_bottom_radius), HEIGHT, taper=math.degrees(math.atan((inner_bottom_radius-inner_top_radius)/HEIGHT)))
s3d.cut(outer, inner)