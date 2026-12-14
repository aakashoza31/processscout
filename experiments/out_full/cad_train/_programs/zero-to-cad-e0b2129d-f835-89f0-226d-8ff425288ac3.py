import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 8.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = (OUTER_DIAMETER - INNER_DIAMETER) / 2 - 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_DISTANCE = (INNER_DIAMETER / 2) - 3.0
NUM_SLOTS = 12
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0

SLOT_RADIUS = INNER_DIAMETER / 2 + SLOT_LENGTH / 2
RIB_RADIUS = INNER_DIAMETER / 2 + RIB_HEIGHT / 2
CUTTER_DEPTH = THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_DISTANCE
TOTAL_HEIGHT = THICKNESS + BOSS_HEIGHT

base = s3d.cylinder("base", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=45)
slot_tool = s3d.extrude("vent slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), CUTTER_DEPTH)
slot_frames = s3d.ring(NUM_SLOTS, SLOT_RADIUS).move(z=THICKNESS / 2 - CUTTER_DEPTH / 2)
s3d.cut(base, s3d.at(slot_tool, on=slot_frames))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(base, boss)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_DISTANCE))
rib_tool = s3d.extrude("underside rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS)
rib_frames = s3d.ring(3, RIB_RADIUS).turn(rx=180).move(z=-RIB_THICKNESS)
s3d.join(base, s3d.at(rib_tool, on=rib_frames))