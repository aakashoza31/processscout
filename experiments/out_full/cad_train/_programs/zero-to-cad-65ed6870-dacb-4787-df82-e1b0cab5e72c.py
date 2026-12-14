import sand3d as s3d
import math

TOTAL_LENGTH = 70.0
OUTER_DIAMETER = 30.0
WALL_THICKNESS = 4.0
CHAMFER_DIST = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0
GRIP_LENGTH = 20.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0
KNURL_PITCH_ANGLE = 30.0
SLOT_WIDTH = 2.0
SLOT_DEPTH = 1.5
VENT_DIAMETER = 6.0

INNER_DIAMETER = OUTER_DIAMETER - 2 * WALL_THICKNESS
SIDE_HOLE_OFFSET = (OUTER_DIAMETER - WALL_THICKNESS) / 2
CUTTER_EXTRA_DEPTH = 2.0
KNURL_CUTTER_LENGTH = OUTER_DIAMETER / 2 + 0.1
VENT_CUTTER_LENGTH = OUTER_DIAMETER + 2
NUM_RIBS = int((TOTAL_LENGTH - GRIP_LENGTH) / RIB_SPACING)
NUM_SLOTS = int(360 / KNURL_PITCH_ANGLE)

body = s3d.tube("body", OUTER_DIAMETER, INNER_DIAMETER, TOTAL_LENGTH)
s3d.chamfer(body, CHAMFER_DIST, edges="all", angle=30)

def groove(z):
    cutter = s3d.cylinder("groove outer", OUTER_DIAMETER - WALL_THICKNESS + 2 * RIB_HEIGHT, RIB_WIDTH)
    core = s3d.cylinder("groove inner", OUTER_DIAMETER - WALL_THICKNESS, RIB_WIDTH + CUTTER_EXTRA_DEPTH)
    s3d.cut(cutter, core)
    cutter = s3d.at(cutter, z=z)
    s3d.cut(body, cutter)

for i in range(NUM_RIBS):
    groove(GRIP_LENGTH + RIB_SPACING / 2 + i * RIB_SPACING)

slot = s3d.box("grip slot", KNURL_WIDTH, KNURL_CUTTER_LENGTH, KNURL_DEPTH)
slots = s3d.at(slot, y=-KNURL_CUTTER_LENGTH / 2, z=GRIP_LENGTH / 2, on=s3d.ring(NUM_SLOTS, 0))
s3d.cut(body, slots)

vent = s3d.cylinder("vent cutter", VENT_DIAMETER, VENT_CUTTER_LENGTH)
vent = s3d.at(vent, y=SIDE_HOLE_OFFSET, z=TOTAL_LENGTH / 2, ry=90)
s3d.cut(body, vent)