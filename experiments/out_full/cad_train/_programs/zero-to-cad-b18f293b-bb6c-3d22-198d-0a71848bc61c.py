import sand3d as s3d
import math

BASE_DIAMETER = 80.0
BASE_HEIGHT = 20.0
CAP_HEIGHT = 30.0
CAP_TOP_DIAMETER = 40.0
WALL_THICKNESS = 3.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 2.0
VENT_SLOT_LENGTH = 15.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_DEPTH = 5.0
VENT_COUNT = 12
CHAMFER_SIZE = 1.0

base_radius = BASE_DIAMETER / 2
cap_top_radius = CAP_TOP_DIAMETER / 2
total_height = BASE_HEIGHT + CAP_HEIGHT
cutter_extra_depth = WALL_THICKNESS + CHAMFER_SIZE + 1.0
inner_base_radius = base_radius - WALL_THICKNESS
cone_slope = (base_radius - cap_top_radius) / CAP_HEIGHT
inner_cone_radius_at_base = base_radius - WALL_THICKNESS * math.sqrt(1 + cone_slope ** 2)
inner_cone_radius_at_top = cap_top_radius - WALL_THICKNESS * math.sqrt(1 + cone_slope ** 2)
slot_center_radius = base_radius - WALL_THICKNESS - VENT_SLOT_WIDTH / 2
mid_z = BASE_HEIGHT / 2

base = s3d.cylinder("outer base", BASE_DIAMETER, BASE_HEIGHT)
cap = s3d.at(s3d.cone("outer cap", BASE_DIAMETER, CAP_HEIGHT, d2=CAP_TOP_DIAMETER), z=BASE_HEIGHT)
s3d.join(base, cap)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)

cavity_cylinder_height = BASE_HEIGHT - WALL_THICKNESS
cavity_cylinder = s3d.at(s3d.cylinder("interior cylinder", inner_base_radius * 2, cavity_cylinder_height), z=WALL_THICKNESS)
cavity_cone_height = total_height - WALL_THICKNESS - BASE_HEIGHT
cavity_cone = s3d.at(s3d.cone("interior taper", inner_cone_radius_at_base * 2, cavity_cone_height, d2=inner_cone_radius_at_top * 2), z=BASE_HEIGHT)
s3d.join(cavity_cylinder, cavity_cone)
s3d.cut(base, cavity_cylinder)

pocket = s3d.at(s3d.box("top pocket", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH), z=total_height - POCKET_DEPTH)
s3d.cut(base, pocket)

vent = s3d.box("vent cutter", VENT_SLOT_DEPTH + cutter_extra_depth, VENT_SLOT_WIDTH, VENT_SLOT_LENGTH)
vent = s3d.at(vent, z=mid_z - VENT_SLOT_LENGTH / 2, on=s3d.ring(VENT_COUNT, slot_center_radius))
s3d.cut(base, vent)