import sand3d as s3d
import math

BOTTOM_RADIUS = 76.2
TOP_RADIUS = 114.3
HEIGHT = 177.292
WALL_THICKNESS = 2.54

slope = (TOP_RADIUS - BOTTOM_RADIUS) / HEIGHT
offset = WALL_THICKNESS * math.sqrt(1 + slope * slope)
inner_bottom_radius = BOTTOM_RADIUS + slope * WALL_THICKNESS - offset
inner_top_radius = TOP_RADIUS - offset
shell = s3d.revolve("LoftedShell", [(0, 0), (BOTTOM_RADIUS, 0), (TOP_RADIUS, HEIGHT), (inner_top_radius, HEIGHT), (inner_bottom_radius, WALL_THICKNESS), (0, WALL_THICKNESS)])