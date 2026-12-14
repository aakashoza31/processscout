import sand3d as s3d
import math
OUTER_DIAMETER = 80
WALL_THICKNESS = 5
CAP_HEIGHT = 30
TOP_OUTER_DIAMETER = 90
HOLE_DIAMETER = 5
HOLE_SPACING = 20
HOLE_ROWS = 2
HOLE_COLS = 3
CHAMFER_DIST = 2
FILLET_RADIUS = 3
RIB_WIDTH = 6
RIB_HEIGHT = 6
RIB_DEPTH = 3
RIB_SPACING = 20
outer_radius = OUTER_DIAMETER / 2
top_outer_radius = TOP_OUTER_DIAMETER / 2
taper = (top_outer_radius - outer_radius) / CAP_HEIGHT
offset_radial = WALL_THICKNESS / math.sqrt(1 + taper ** 2)
offset_vertical = WALL_THICKNESS * taper / math.sqrt(1 + taper ** 2)
inner_top_radius = top_outer_radius - offset_radial
inner_bottom_z = WALL_THICKNESS
inner_bottom_outer_z = inner_bottom_z + offset_vertical
inner_bottom_radius = outer_radius + taper * inner_bottom_outer_z - offset_radial
cap_profile = s3d.poly([(outer_radius - CHAMFER_DIST, 0), (outer_radius + taper * CHAMFER_DIST, CHAMFER_DIST), (top_outer_radius, CAP_HEIGHT - FILLET_RADIUS), s3d.arc(center=(top_outer_radius - FILLET_RADIUS, CAP_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=math.degrees(math.atan(taper)), end=90), (inner_top_radius, CAP_HEIGHT - WALL_THICKNESS), (inner_bottom_radius, inner_bottom_z), (outer_radius - CHAMFER_DIST, inner_bottom_z)])
cap = s3d.revolve("Cap", cap_profile)