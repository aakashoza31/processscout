import sand3d as s3d
import math

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 10.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 0.2

profile = s3d.poly([(0, 0), (BRACKET_WIDTH, 0), (BRACKET_WIDTH, BRACKET_THICKNESS - FILLET_RADIUS), s3d.arc(center=(BRACKET_WIDTH - FILLET_RADIUS, BRACKET_THICKNESS - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, BRACKET_THICKNESS)])
inner = s3d.offset(profile, -WALL_THICKNESS)
outer_solid = s3d.extrude("bracket", profile, BRACKET_LENGTH, on=s3d.Frame((-BRACKET_LENGTH / 2, -BRACKET_WIDTH / 2, 0), normal=(1, 0, 0), up=(0, 0, 1)))
inner_solid = s3d.extrude("inner", inner, BRACKET_LENGTH, on=s3d.Frame((-BRACKET_LENGTH / 2, -BRACKET_WIDTH / 2, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(outer_solid, inner_solid)