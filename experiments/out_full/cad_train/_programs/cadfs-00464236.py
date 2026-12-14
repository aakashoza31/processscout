import sand3d as s3d
import math
OUTER_RADIUS = 6.71
DEPTH = 20.67
DRAFT_ANGLE = math.radians(2.9)
WALL_THICKNESS = 1.0
outer_bottom_radius = OUTER_RADIUS - DEPTH * math.tan(DRAFT_ANGLE)
radial_wall_offset = WALL_THICKNESS / math.cos(DRAFT_ANGLE)
inner_top_radius = OUTER_RADIUS - radial_wall_offset
inner_bottom_radius = outer_bottom_radius - radial_wall_offset
cup = s3d.revolve("ShelledExtrusion", [(0, 0), (outer_bottom_radius, 0), (OUTER_RADIUS, DEPTH), (0, DEPTH), (0, DEPTH - WALL_THICKNESS), (inner_top_radius, DEPTH - WALL_THICKNESS), (inner_bottom_radius, 0)])