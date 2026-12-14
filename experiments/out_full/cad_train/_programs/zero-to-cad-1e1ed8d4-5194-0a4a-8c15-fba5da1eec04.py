import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 30.0
BASE_THICKNESS = 4.0
BASE_CORNER_RADIUS = 5.0
WALL_THICKNESS = 2.0
LOOP_OUTER_RADIUS = 12.0
LOOP_INNER_RADIUS = 9.0
LOOP_SPACING = 30.0
LOOP_HEIGHT = 10.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0
CABLE_SLOT_WIDTH = 6.0
CABLE_SLOT_DEPTH = 3.0
BASE_FILLET_RADIUS = 1.0

plate = s3d.extrude("base_plate", s3d.rect(OVERALL_LENGTH, OVERALL_WIDTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
rib_center_x = -OVERALL_LENGTH / 2 + RIB_WIDTH / 2 + 5
rib = s3d.at(s3d.box("underside_rib", RIB_WIDTH, OVERALL_WIDTH - 10, RIB_HEIGHT), x=rib_center_x)
s3d.join(plate, rib)

rings = s3d.tube("loop_ring", LOOP_OUTER_RADIUS * 2, LOOP_INNER_RADIUS * 2, LOOP_HEIGHT)
rings = s3d.fillet(rings, BASE_FILLET_RADIUS)
rings = s3d.at(rings, z=BASE_THICKNESS)
rings = s3d.at(rings, on=s3d.ring(2, LOOP_SPACING / 2))
s3d.join(plate, rings)

s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
slot_center_y = OVERALL_WIDTH / 2 - CABLE_SLOT_WIDTH / 2
slot = s3d.at(s3d.box("cable_slot_cutter", CABLE_SLOT_WIDTH, CABLE_SLOT_DEPTH, BASE_THICKNESS + RIB_HEIGHT), y=slot_center_y)
s3d.cut(plate, slot)
