import sand3d as s3d
import math

LENGTH = 80.0
WIDTH = 30.0
BASE_HEIGHT = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_EDGE_MARGIN = 5.0
TOP_FILLET_RADIUS = 2.0
EDGE_FILLET_RADIUS = 1.0

half_length = LENGTH / 2
half_width = WIDTH / 2
arc_center_y = half_width + (TOP_FILLET_RADIUS**2 - half_length**2) / (2 * TOP_FILLET_RADIUS)
arc_radius = half_length**2 / (2 * TOP_FILLET_RADIUS) + TOP_FILLET_RADIUS
arc_start = math.degrees(math.atan2(half_width - arc_center_y, half_length))
arc_end = 180 - arc_start
profile = s3d.poly([(-half_length, -half_width), (half_length, -half_width), (half_length, half_width), *s3d.arc(center=(0, arc_center_y), r=arc_radius, start=arc_start, end=arc_end)])
plate = s3d.extrude("plate", profile, BASE_HEIGHT)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING).move(x=-RIB_SPACING/6), z=BASE_HEIGHT)
s3d.join(plate, ribs)
hole_count = int((LENGTH - 2 * HOLE_EDGE_MARGIN) // HOLE_SPACING) + 1
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(hole_count, 1, HOLE_SPACING), depth=BASE_HEIGHT + RIB_HEIGHT + 2)
s3d.chamfer(plate, EDGE_FILLET_RADIUS, angle=30)