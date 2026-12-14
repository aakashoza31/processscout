import sand3d as s3d
PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
HUB_RADIUS = 15.0
HUB_HEIGHT = 10.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_SPACING = 20.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 30.0
CHAMFER_DIST = 1.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 6.0
RIB_LENGTH_X = PLATE_LENGTH - 2 * RIB_THICKNESS
RIB_LENGTH_Y = PLATE_WIDTH - 2 * RIB_THICKNESS
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, edges="bottom")
hub = s3d.at(s3d.cylinder("hub", 2 * HUB_RADIUS, HUB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, hub)
s3d.hole(plate, SLOT_WIDTH, on=s3d.grid(2, 2, 2 * SLOT_SPACING, 2 * SLOT_SPACING), depth=PLATE_THICKNESS)
# Replace round openings with the specified rectangular slots.
for x in (-SLOT_SPACING, SLOT_SPACING):
    for y in (-SLOT_SPACING, SLOT_SPACING):
        cutter = s3d.at(s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS), x=x, y=y)
        s3d.cut(plate, cutter)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET), depth=PLATE_THICKNESS)
ribs = s3d.at(s3d.extrude("rib_x", s3d.rect(RIB_LENGTH_X, RIB_WIDTH), RIB_THICKNESS), z=PLATE_THICKNESS + HUB_HEIGHT - RIB_THICKNESS)
rib_y = s3d.at(s3d.extrude("rib_y", s3d.rect(RIB_WIDTH, RIB_LENGTH_Y), RIB_THICKNESS), z=PLATE_THICKNESS + HUB_HEIGHT - RIB_THICKNESS)
s3d.join(plate, ribs, rib_y)