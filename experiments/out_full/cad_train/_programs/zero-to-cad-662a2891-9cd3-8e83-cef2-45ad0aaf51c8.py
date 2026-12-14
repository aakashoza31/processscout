import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 70
LEAF_THICKNESS = 70
TIP_FILLET_RADIUS = 30
RIB_PROTRUSION = 8
RIB_WIDTH = 12
RIB_SPACING = 30
SPINE_WIDTH = 6
CHAMFER_DISTANCE = 2
HOLE_DIAMETER = 8
HOLE_OFFSET_FROM_TIP = 15
HOLE_SPACING_X = 24

rear_y = -LEAF_LENGTH / 2
front_y = LEAF_LENGTH / 2
half_width = LEAF_WIDTH / 2
arc_center_y = front_y - TIP_FILLET_RADIUS
arc_right_x = half_width - TIP_FILLET_RADIUS
arc_left_x = -arc_right_x
leaf = s3d.extrude("Leaf", s3d.poly([
    (-half_width + CHAMFER_DISTANCE, rear_y),
    (half_width - CHAMFER_DISTANCE, rear_y),
    (half_width, rear_y + CHAMFER_DISTANCE),
    (half_width, arc_center_y),
    s3d.arc(center=(arc_right_x, arc_center_y), r=TIP_FILLET_RADIUS, start=0, end=90),
    (arc_left_x, front_y),
    s3d.arc(center=(arc_left_x, arc_center_y), r=TIP_FILLET_RADIUS, start=90, end=180),
    (-half_width, rear_y + CHAMFER_DISTANCE),
    (-half_width + CHAMFER_DISTANCE, rear_y),
]), LEAF_THICKNESS)

rib_profile = s3d.poly([
    (-RIB_WIDTH / 2 + CHAMFER_DISTANCE, rear_y),
    (RIB_WIDTH / 2 - CHAMFER_DISTANCE, rear_y),
    (RIB_WIDTH / 2, rear_y + CHAMFER_DISTANCE),
    (RIB_WIDTH / 2, front_y),
    (-RIB_WIDTH / 2, front_y),
    (-RIB_WIDTH / 2, rear_y + CHAMFER_DISTANCE),
])
rib = s3d.at(s3d.extrude("Rib", rib_profile, RIB_PROTRUSION), z=LEAF_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(2, 1, RIB_SPACING))
spine_profile = s3d.poly([
    (-SPINE_WIDTH / 2 + CHAMFER_DISTANCE, rear_y),
    (SPINE_WIDTH / 2 - CHAMFER_DISTANCE, rear_y),
    (SPINE_WIDTH / 2, rear_y + CHAMFER_DISTANCE),
    (SPINE_WIDTH / 2, front_y),
    (-SPINE_WIDTH / 2, front_y),
    (-SPINE_WIDTH / 2, rear_y + CHAMFER_DISTANCE),
])
spine = s3d.at(s3d.extrude("Spine", spine_profile, RIB_PROTRUSION), z=LEAF_THICKNESS)
s3d.join(leaf, ribs, spine)
hole_y = rear_y + HOLE_OFFSET_FROM_TIP
s3d.hole(leaf, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING_X).move(y=hole_y))