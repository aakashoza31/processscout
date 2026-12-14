import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 40.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
THROUGH_HOLE_DIAMETER = 6.0
HOLE_CENTER_ANGLE = 45.0
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 3.0
RIB_HEIGHT = 8.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
hole_offset_radius = (inner_radius + outer_radius) / 2
cutter_length = CAP_HEIGHT + 2 + WALL_THICKNESS

shell = s3d.revolve("CapShell", [
    (inner_radius, 0),
    (inner_radius, CAP_HEIGHT - GROOVE_WIDTH),
    (outer_radius, CAP_HEIGHT - GROOVE_WIDTH),
    (outer_radius, CAP_HEIGHT - CHAMFER_DISTANCE),
    (outer_radius - CHAMFER_DISTANCE, CAP_HEIGHT),
    (outer_radius - GROOVE_DEPTH + CHAMFER_DISTANCE, CAP_HEIGHT),
    (outer_radius - GROOVE_DEPTH, CAP_HEIGHT - CHAMFER_DISTANCE),
    (outer_radius - GROOVE_DEPTH, 0),
])
rib = s3d.at(s3d.box("ReinforcementRib", RIB_THICKNESS, WALL_THICKNESS, RIB_HEIGHT),
             x=outer_radius - RIB_THICKNESS / 2, z=(CAP_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(shell, rib)
angle = math.radians(HOLE_CENTER_ANGLE)
hole_frame = s3d.Frame(
    (-hole_offset_radius * math.sin(angle), hole_offset_radius * math.cos(angle), 0),
    normal=(math.cos(angle), math.sin(angle), 0), up=(0, 0, 1))
s3d.hole(shell, THROUGH_HOLE_DIAMETER, on=hole_frame)