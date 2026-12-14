import sand3d as s3d
import math

LEVER_LENGTH = 90.0
LEVER_MAX_WIDTH = 20.0
LEVER_THICKNESS = 10.0
PIVOT_CLEARANCE_RADIUS = 6.0
RELIEF_CENTER_OFFSET = 15.0
RELIEF_WIDTH = 12.0
RELIEF_DEPTH = 5.0
EDGE_FILLET_RADIUS = 1.0
HOLE_DIAMETER = 8.0

path = s3d.spline([(-LEVER_LENGTH / 2, 0, 0), (-LEVER_LENGTH * 0.2, 5, 0), (LEVER_LENGTH / 2, 0, 0)], tangents=((1, 0, 0), (1, 0, 0)))
profile = s3d.ellipse(LEVER_THICKNESS, LEVER_MAX_WIDTH)
lever = s3d.sweep("LeverBody", profile, path)
s3d.hole(lever, PIVOT_CLEARANCE_RADIUS * 2, on=(-LEVER_LENGTH / 2, 0))
s3d.hole(lever, HOLE_DIAMETER, on=[(-LEVER_LENGTH / 2 + LEVER_LENGTH * 0.4, 0), (-LEVER_LENGTH / 2 + LEVER_LENGTH * 0.7, 0)])
relief = s3d.box("ReliefCutter", RELIEF_WIDTH, LEVER_THICKNESS + 0.1, RELIEF_DEPTH)
s3d.cut(lever, s3d.at(relief, x=-LEVER_LENGTH / 2 + RELIEF_CENTER_OFFSET))
s3d.soften(lever, EDGE_FILLET_RADIUS, angle=30)