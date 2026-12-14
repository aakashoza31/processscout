import sand3d as s3d
import math

OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
TUBE_LENGTH = 80.0
NOTCH_DEPTH = 5.0
FILLET_RADIUS = 0.5
CLEARANCE_HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
END_CAP_THICKNESS = 4.0

# Radius-height samples of the circular outer barrel profile, evenly spaced along its height and rounded to 0.01 mm.
OUTER_PROFILE = [(0, 0), (OUTER_RADIUS, 0), (32.81, 10), (34.38, 20), (35.0, 40), (34.38, 60), (32.81, 70), (OUTER_RADIUS, 80), (0, 80)]
body = s3d.revolve("Body", OUTER_PROFILE)
# Inner profile samples follow the same circular arc inward by wall thickness, between the end caps.
CAVITY_PROFILE = [(0, 4), (28, 4), (30.75, 10), (32.38, 20), (33.0, 40), (32.38, 60), (30.75, 70), (28, 76), (0, 76)]
cavity = s3d.revolve("Cavity", CAVITY_PROFILE)
s3d.cut(body, cavity)
hole_tool = s3d.cylinder("Clearance cutter", CLEARANCE_HOLE_DIAMETER, OUTER_RADIUS * 2 + WALL_THICKNESS * 2)
hole_tool = s3d.at(hole_tool, x=OUTER_RADIUS - WALL_THICKNESS / 2, z=-TUBE_LENGTH / 2 + HOLE_SPACING / 2)
cutters = s3d.at(hole_tool, on=s3d.grid(1, 6, 0, HOLE_SPACING))
s3d.cut(body, cutters)
