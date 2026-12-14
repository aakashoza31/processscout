import sand3d as s3d
import math

OUTER_LENGTH = 80.0
OUTER_WIDTH = 60.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_LENGTH = 50.0
RIB_WIDTH = 40.0
RIB_HEIGHT = 5.0
FILLET_RADIUS = 1.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_HEIGHT = 20.0
VENT_SLOT_SPACING = 10.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_OFFSET = 10.0

plate = s3d.at(s3d.box("plate", OUTER_LENGTH, OUTER_WIDTH, WALL_THICKNESS), z=RIB_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=0)
s3d.fillet(rib, FILLET_RADIUS, edges="side")
inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
slot_count = int(inner_length // VENT_SLOT_SPACING) + 1
slots = s3d.box("vent slot", VENT_SLOT_WIDTH, WALL_THICKNESS, min(VENT_SLOT_HEIGHT, WALL_THICKNESS))
s3d.cut(plate, s3d.at(slots, on=s3d.grid(slot_count, 1, VENT_SLOT_SPACING).move(y=OUTER_WIDTH / 2 - WALL_THICKNESS / 2, z=RIB_HEIGHT + WALL_THICKNESS / 2)))
hole_x = OUTER_LENGTH / 2 - MOUNT_HOLE_OFFSET
hole_y = OUTER_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIA, depth=WALL_THICKNESS + RIB_HEIGHT + 2, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y).move(z=RIB_HEIGHT))
recess = s3d.box("side recess", WALL_THICKNESS, 8.0, min(12.0, WALL_THICKNESS))
s3d.cut(plate, s3d.at(recess, x=OUTER_LENGTH / 2 - WALL_THICKNESS / 2, z=RIB_HEIGHT + WALL_THICKNESS / 2))