import sand3d as s3d
import math
OUTER_DIAMETER = 60.0
ROD_LENGTH = 80.0
WALL_THICKNESS = 4.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 10.0
ARC_OFFSET = 8.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 30.0
SLOT_DEPTH = 5.0
outer_radius = OUTER_DIAMETER / 2
arc_half_height = ROD_LENGTH / 2
arc_circle_radius = (arc_half_height ** 2 + ARC_OFFSET ** 2) / (2 * ARC_OFFSET)
arc_center_radius = outer_radius - (arc_circle_radius - ARC_OFFSET)
inner_circle_radius = arc_circle_radius - WALL_THICKNESS
start_angle = -math.degrees(math.asin(arc_half_height / arc_circle_radius))
outer_profile = s3d.poly([(0, 0), (outer_radius, 0), s3d.arc(center=(arc_center_radius, arc_half_height), r=arc_circle_radius, start=start_angle, end=-start_angle), (0, ROD_LENGTH)])
outer = s3d.revolve("Barrel", outer_profile)
inner_angle = -math.degrees(math.asin((arc_half_height - WALL_THICKNESS) / inner_circle_radius))
inner_end_radius = arc_center_radius + math.sqrt(inner_circle_radius ** 2 - (arc_half_height - WALL_THICKNESS) ** 2)
cavity_profile = s3d.poly([(0, WALL_THICKNESS), (inner_end_radius, WALL_THICKNESS), s3d.arc(center=(arc_center_radius, arc_half_height), r=inner_circle_radius, start=inner_angle, end=-inner_angle), (0, ROD_LENGTH - WALL_THICKNESS)])
cavity = s3d.revolve("Cavity", cavity_profile)
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIAMETER, on=outer.face("top"))
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH + WALL_THICKNESS), z=ROD_LENGTH - SLOT_DEPTH - WALL_THICKNESS)
s3d.cut(outer, slot)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="all", angle=30)
