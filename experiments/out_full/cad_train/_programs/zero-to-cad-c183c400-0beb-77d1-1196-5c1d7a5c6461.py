import sand3d as s3d

CHANNEL_LENGTH = 80.0
OUTER_SIZE = 40.0
WALL_THICKNESS = 1.5
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 20.0
CHAMFER_SIZE = 0.5

body = s3d.extrude("Channel", s3d.rect(OUTER_SIZE, OUTER_SIZE), CHANNEL_LENGTH)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(OUTER_SIZE - 2 * WALL_THICKNESS, OUTER_SIZE - 2 * WALL_THICKNESS), CHANNEL_LENGTH), z=WALL_THICKNESS)
s3d.cut(body, cavity)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, WALL_THICKNESS * 2, SLOT_LENGTH), y=OUTER_SIZE / 2 - WALL_THICKNESS, z=CHANNEL_LENGTH / 2 - SLOT_LENGTH / 2)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER, depth=OUTER_SIZE, on=s3d.grid(1, 2, 0, CHANNEL_LENGTH - 2 * HOLE_OFFSET).turn(rx=90))
s3d.chamfer(body, CHAMFER_SIZE, edges="side")