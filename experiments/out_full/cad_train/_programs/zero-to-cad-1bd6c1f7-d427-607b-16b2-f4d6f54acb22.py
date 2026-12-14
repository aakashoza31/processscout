import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 12.0
WALL_THICKNESS = 1.5
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0
RIB_CENTER_OFFSET = 30.0
BEARING_HOLE_DIAMETER = 4.0
BEARING_HOLE_OFFSET = 10.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 6.0
SLOT_CENTER_OFFSET = -30.0
CHAMFER_DISTANCE = 0.4

half_length = ARM_LENGTH / 2
half_width = ARM_WIDTH / 2
inner_x = half_length - WALL_THICKNESS
inner_y = half_width - WALL_THICKNESS
inner_bevel_end = half_length + half_width - CHAMFER_DISTANCE - WALL_THICKNESS * math.sqrt(2)
arm = s3d.extrude("Arm", s3d.poly([(-half_length + CHAMFER_DISTANCE, -half_width), (half_length - CHAMFER_DISTANCE, -half_width), (half_length, -half_width + CHAMFER_DISTANCE), (half_length, half_width - CHAMFER_DISTANCE), (half_length - CHAMFER_DISTANCE, half_width), (-half_length + CHAMFER_DISTANCE, half_width), (-half_length, half_width - CHAMFER_DISTANCE), (-half_length, -half_width + CHAMFER_DISTANCE)]), ARM_THICKNESS)
cavity_profile = s3d.poly([(-inner_x + (inner_bevel_end - inner_y), -inner_y), (inner_x - (inner_bevel_end - inner_y), -inner_y), (inner_x, -inner_bevel_end + inner_x), (inner_x, inner_bevel_end - inner_x), (inner_x - (inner_bevel_end - inner_y), inner_y), (-inner_x + (inner_bevel_end - inner_y), inner_y), (-inner_x, inner_bevel_end - inner_x), (-inner_x, -inner_bevel_end + inner_x)])
cavity = s3d.at(s3d.extrude("Closed cavity", cavity_profile, ARM_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(arm, cavity)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=RIB_CENTER_OFFSET, y=half_width + RIB_THICKNESS / 2, z=(ARM_THICKNESS - RIB_HEIGHT) / 2)
s3d.join(arm, rib)
slot_extra_depth = WALL_THICKNESS + SLOT_HEIGHT
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, slot_extra_depth, SLOT_HEIGHT), x=SLOT_CENTER_OFFSET, y=-half_width + slot_extra_depth / 2, z=(ARM_THICKNESS - SLOT_HEIGHT) / 2)
s3d.cut(arm, slot)
hole_x = -half_length + BEARING_HOLE_OFFSET
s3d.hole(arm, BEARING_HOLE_DIAMETER, on=(hole_x, 0))