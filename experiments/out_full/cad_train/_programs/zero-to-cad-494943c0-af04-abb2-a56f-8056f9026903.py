import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
LENGTH = 60
VENT_SLOT_WIDTH = 5
VENT_SLOT_HEIGHT = 10
VENT_SLOT_DEPTH = WALL_THICKNESS + 0.5
NUM_SLOTS = 12
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_OFFSET = 15
CHAMFER_SIZE = 1
RIB_WIDTH = 6
RIB_HEIGHT = 12
RIB_THICKNESS = WALL_THICKNESS
NUM_RIBS = 3

INNER_DIAMETER = OUTER_DIAMETER - 2 * WALL_THICKNESS
CAVITY_HEIGHT = LENGTH - 2 * WALL_THICKNESS
OUTER_RADIUS = OUTER_DIAMETER / 2
SLOT_RADIUS = OUTER_RADIUS - VENT_SLOT_DEPTH / 2

body = s3d.cylinder("Body", OUTER_DIAMETER, LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", INNER_DIAMETER, CAVITY_HEIGHT), z=WALL_THICKNESS)
body = s3d.cut(body, cavity)

slot = s3d.at(s3d.box("VentSlot", VENT_SLOT_DEPTH, VENT_SLOT_WIDTH, LENGTH), z=LENGTH / 2)
body = s3d.cut(body, s3d.at(slot, on=s3d.ring(NUM_SLOTS, SLOT_RADIUS)))

rib = s3d.at(s3d.box("RibCut", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=OUTER_RADIUS - RIB_THICKNESS / 2, z=LENGTH / 2)
rib_tools = [s3d.at(s3d.copy(rib), z=z) for z in [LENGTH / 4, LENGTH / 2, 3 * LENGTH / 4]]
s3d.delete(rib)
body = s3d.cut(body, rib_tools)

s3d.hole(body, MOUNT_HOLE_DIA, depth=LENGTH, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom")