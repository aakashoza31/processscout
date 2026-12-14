import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
LENGTH = 50.0
CENTRAL_HOLE_DIAMETER = 12.0
SCREW_HOLE_DIAMETER = 5.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
CHAMFER_DISTANCE = 0.5
inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
screw_radius = inner_diameter / 2 - WALL_THICKNESS / 2
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS / math.cos(math.pi / 6)
cavity_height = LENGTH - 2 * WALL_THICKNESS
cavity_slot_center_y = OUTER_DIAMETER / 2 - SLOT_WIDTH / 2 - WALL_THICKNESS
cavity_slot_length = SLOT_LENGTH - 2 * WALL_THICKNESS
cavity_slot_width = SLOT_WIDTH - 2 * WALL_THICKNESS
body = s3d.extrude("body", s3d.polygon(6, OUTER_DIAMETER), LENGTH, on=s3d.Frame().turn(rz=30))
slot = s3d.at(s3d.box("profile extension", SLOT_LENGTH, SLOT_WIDTH, LENGTH), y=OUTER_DIAMETER / 2 - SLOT_WIDTH / 2)
s3d.join(body, slot)
cavity = s3d.extrude("cavity", s3d.polygon(6, inner_radius * 2), cavity_height, on=s3d.Frame((0, 0, WALL_THICKNESS)).turn(rz=30))
cavity_slot = s3d.at(s3d.box("cavity extension", cavity_slot_length, cavity_slot_width, cavity_height), y=cavity_slot_center_y, z=WALL_THICKNESS)
s3d.join(cavity, cavity_slot)
s3d.cut(body, cavity)
s3d.hole(body, CENTRAL_HOLE_DIAMETER, depth=LENGTH)
s3d.hole(body, SCREW_HOLE_DIAMETER, depth=LENGTH, on=s3d.ring(6, screw_radius))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side", angle=30)