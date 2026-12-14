import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
KEY_SLOT_WIDTH = 10.0
KEY_SLOT_LENGTH = 30.0
TAPPED_HOLE_DIAMETER = 5.0
TAPPED_HOLE_DEPTH = PLATE_THICKNESS - 0.5
TAPPED_HOLE_OFFSET = 20.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_SPACING = 15.0
HOLE_CHAMFER = 0.3
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
slot_y = -(PLATE_WIDTH / 2 - CORNER_RADIUS - KEY_SLOT_WIDTH / 2)
s3d.cut(plate, s3d.at(s3d.box("key_slot", KEY_SLOT_LENGTH, KEY_SLOT_WIDTH, PLATE_THICKNESS * 3), y=slot_y, z=-PLATE_THICKNESS))
mount_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
mount_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(-mount_x, -mount_y), (mount_x, -mount_y), (mount_x, mount_y), (-mount_x, mount_y)])
tapped_x = -PLATE_LENGTH / 2 + TAPPED_HOLE_OFFSET
s3d.hole(plate, TAPPED_HOLE_DIAMETER, on=(tapped_x, 0), depth=TAPPED_HOLE_DEPTH)
s3d.cut(plate, s3d.at(s3d.cone("mouth_chamfer", TAPPED_HOLE_DIAMETER + 2 * HOLE_CHAMFER, HOLE_CHAMFER, d2=TAPPED_HOLE_DIAMETER), x=tapped_x))
rib_start = -PLATE_LENGTH / 2 + MOUNT_HOLE_OFFSET + RIB_SPACING
rib_count = 4
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_WIDTH - 2 * CORNER_RADIUS, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=rib_start + (rib_count - 1) * RIB_SPACING / 2), z=0)
s3d.join(plate, ribs)
