import sand3d as s3d
import math

RIGHT_RADIUS = 69
LEFT_RADIUS = RIGHT_RADIUS
CENTER_SPACING = 32.5
HALF_THICKNESS = 25
FILLET_RADIUS = 9
ARC_SEGMENTS = 96
BEVEL_SEGMENTS = 8

HALF_SPACING = CENTER_SPACING / 2
profile = s3d.poly([
    (HALF_SPACING, -RIGHT_RADIUS),
    s3d.arc(center=(HALF_SPACING, 0), r=RIGHT_RADIUS, start=-90, end=90),
    (-HALF_SPACING, RIGHT_RADIUS),
    s3d.arc(center=(-HALF_SPACING, 0), r=LEFT_RADIUS, start=90, end=270),
])
part = s3d.extrude("Rounded extruded profile", profile, HALF_THICKNESS)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")