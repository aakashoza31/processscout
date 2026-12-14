import sand3d as s3d
import math
OUTER_DIAMETER = 100.0
HUB_DIAMETER = 40.0
DISK_THICKNESS = 10.0
HUB_HEIGHT = 15.0
WALL_THICKNESS = 3.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DIAMETER = 6.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 12
CHAMFER_DISTANCE = 0.5
SHAFT_HOLE_DIAMETER = 8.0
VENT_HOLE_DIAMETER = 2.0
VENT_HOLE_COUNT = 6
outer_radius = OUTER_DIAMETER / 2
hub_radius = HUB_DIAMETER / 2
rim_width = (OUTER_DIAMETER - HUB_DIAMETER) / 2
blind_hole_depth = DISK_THICKNESS - WALL_THICKNESS - 1.0
hole_radius = hub_radius + rim_width / 2
countersink_depth = (COUNTERSINK_DIAMETER - HOLE_DIAMETER) / 2 / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
straight_depth = blind_hole_depth - countersink_depth
part = s3d.tube("Shelled annular part", OUTER_DIAMETER, HUB_DIAMETER, HUB_HEIGHT)
cavity_outer_radius = outer_radius - WALL_THICKNESS
cavity_inner_radius = hub_radius + WALL_THICKNESS
cavity_depth = HUB_HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.tube("enclosed cavity", cavity_outer_radius * 2, cavity_inner_radius * 2, cavity_depth)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(part, cavity)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")
s3d.hole(part, HOLE_DIAMETER, depth=straight_depth, on=s3d.ring(HOLE_COUNT, hole_radius).move(z=HUB_HEIGHT - blind_hole_depth))
s3d.hole(part, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), depth=blind_hole_depth, on=s3d.ring(HOLE_COUNT, hole_radius).move(z=HUB_HEIGHT))