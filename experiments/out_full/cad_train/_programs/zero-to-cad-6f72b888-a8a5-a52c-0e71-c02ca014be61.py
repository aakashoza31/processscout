import sand3d as s3d
import math

OUTER_DIAMETER = 100.0
THICKNESS = 10.0
HEIGHT = 15.0
ARC_ANGLE = 120.0
CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 4

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - THICKNESS
center_x = -outer_radius * (1 + math.cos(math.radians(ARC_ANGLE))) / 2
center_y = -outer_radius * math.sin(math.radians(ARC_ANGLE)) / 2
profile = s3d.poly([
    s3d.arc(center=(center_x, center_y), r=outer_radius, start=0, end=ARC_ANGLE),
    (center_x + inner_radius * math.cos(math.radians(ARC_ANGLE)), center_y + inner_radius * math.sin(math.radians(ARC_ANGLE))),
    s3d.arc(center=(center_x, center_y), r=inner_radius, start=ARC_ANGLE, end=0),
    (center_x + outer_radius, center_y),
])
sector = s3d.extrude("SectorAnnulus", profile, HEIGHT)
s3d.chamfer(sector, CHAMFER, edges="top")
hole_circle_radius = (inner_radius + outer_radius) / 2
s3d.hole(sector, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, hole_circle_radius).move(x=center_x, y=center_y), depth=HEIGHT + 2 * CHAMFER)
