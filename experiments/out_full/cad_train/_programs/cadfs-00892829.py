import sand3d as s3d
import math
OUTER_RADIUS = 15.0
OUTER_TOP_CENTER_Y = 75.0
OUTER_BOTTOM_CENTER_Y = -75.0
THICKNESS = 10.0
EXTRUSION_OFFSET = 25.0
HOLE_RADIUS = 7.5
HOLE_CENTERS_Y = [75.0, -75.0, -25.0]
plate = s3d.extrude("CapsulePlate", s3d.poly([(-OUTER_RADIUS, OUTER_BOTTOM_CENTER_Y), (-OUTER_RADIUS, OUTER_TOP_CENTER_Y), s3d.arc(center=(0, OUTER_TOP_CENTER_Y), r=OUTER_RADIUS, start=180, end=0), (OUTER_RADIUS, OUTER_BOTTOM_CENTER_Y), s3d.arc(center=(0, OUTER_BOTTOM_CENTER_Y), r=OUTER_RADIUS, start=0, end=-180)]), THICKNESS)
s3d.at(plate, z=0)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[s3d.Frame((0, y, 0)) for y in HOLE_CENTERS_Y])