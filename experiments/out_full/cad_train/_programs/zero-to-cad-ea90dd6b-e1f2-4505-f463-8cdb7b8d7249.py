import sand3d as s3d

OUTER_DIAMETER = 50
HEIGHT = 20
WALL_THICKNESS = 2
SLOT_WIDTH = 8
SLOT_LENGTH = 30
BLIND_HOLE_DIAMETER = 6
BLIND_HOLE_DEPTH = 12
INNER_FILLET_RADIUS = 1.5
BASE_CHAMFER = 0.5
MOUNT_HOLE_DIAMETER = 3
MOUNT_HOLE_DISTANCE = 20
MOUNT_HOLE_OFFSET = 12

body = s3d.cylinder("Knob", OUTER_DIAMETER, HEIGHT)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=HEIGHT + 2 * BASE_CHAMFER,
         on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, MOUNT_HOLE_DISTANCE).turn(rz=90))
slot_depth = HEIGHT / 2
slot_center_z = HEIGHT / 2 + (HEIGHT / 2 - SLOT_LENGTH / 2)
slot_cutter_extra = 2
slot_cutter_length = slot_depth + slot_cutter_extra
slot_cutter_center_x = OUTER_DIAMETER / 2 - slot_depth / 2 + slot_cutter_extra / 2
slot = s3d.box("SideSlotCutter", slot_cutter_length, SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.at(slot, x=slot_cutter_center_x, y=0, z=slot_center_z)
s3d.cut(body, slot)