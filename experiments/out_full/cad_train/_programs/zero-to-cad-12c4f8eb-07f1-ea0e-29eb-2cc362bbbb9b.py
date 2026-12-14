import sand3d as s3d
import math

SHIM_LENGTH = 80.0
SHIM_WIDTH = 40.0
SHIM_THICKNESS = 2.0
FILLET_RADIUS = 3.0
STAR_OUTER_RADIUS = 4.0
STAR_INNER_RADIUS = 2.0
ROWS = 2
COLS = 3
SPACING_X = 20.0
SPACING_Y = 12.0

plate = s3d.extrude("Shim", s3d.rect(SHIM_LENGTH, SHIM_WIDTH, r=FILLET_RADIUS), SHIM_THICKNESS)
# Alternating outer and inner radii at 36-degree steps make the five-point star.
star_profile = s3d.poly([
    (STAR_OUTER_RADIUS * math.cos(math.radians(-90)), STAR_OUTER_RADIUS * math.sin(math.radians(-90))),
    (STAR_INNER_RADIUS * math.cos(math.radians(-54)), STAR_INNER_RADIUS * math.sin(math.radians(-54))),
    (STAR_OUTER_RADIUS * math.cos(math.radians(-18)), STAR_OUTER_RADIUS * math.sin(math.radians(-18))),
    (STAR_INNER_RADIUS * math.cos(math.radians(18)), STAR_INNER_RADIUS * math.sin(math.radians(18))),
    (STAR_OUTER_RADIUS * math.cos(math.radians(54)), STAR_OUTER_RADIUS * math.sin(math.radians(54))),
    (STAR_INNER_RADIUS * math.cos(math.radians(90)), STAR_INNER_RADIUS * math.sin(math.radians(90))),
    (STAR_OUTER_RADIUS * math.cos(math.radians(126)), STAR_OUTER_RADIUS * math.sin(math.radians(126))),
    (STAR_INNER_RADIUS * math.cos(math.radians(162)), STAR_INNER_RADIUS * math.sin(math.radians(162))),
    (STAR_OUTER_RADIUS * math.cos(math.radians(198)), STAR_OUTER_RADIUS * math.sin(math.radians(198))),
    (STAR_INNER_RADIUS * math.cos(math.radians(234)), STAR_INNER_RADIUS * math.sin(math.radians(234))),
])
cutter = s3d.extrude("Star cutter", star_profile, SHIM_THICKNESS * 3, both=True)
s3d.cut(plate, s3d.at(cutter, on=s3d.grid(COLS, ROWS, SPACING_X, SPACING_Y)))