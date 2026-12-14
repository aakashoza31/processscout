import sand3d as s3d
import math
DISC_RADIUS = 45.0
DISC_THICKNESS = 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
RIM_FILLET_RADIUS = 3.0
CENTRAL_HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 0.5
NUM_BLADES = 6
SLOT_WIDTH = 5.0
SLOT_LENGTH = 8.0
SLOT_CENTER_RADIUS = (DISC_RADIUS + BOSS_RADIUS) / 2.0
SLOT_DEPTH = DISC_THICKNESS + BOSS_HEIGHT + 1.0
base = s3d.cylinder("Impeller", 2 * DISC_RADIUS, DISC_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=DISC_THICKNESS / 2)
base = s3d.join(base, boss)
base = s3d.fillet(base, RIM_FILLET_RADIUS, edges="top")
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
cutter = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + DISC_THICKNESS)
cutter = s3d.at(cutter, z=DISC_THICKNESS + BOSS_HEIGHT - SLOT_DEPTH, on=s3d.ring(NUM_BLADES, SLOT_CENTER_RADIUS))
s3d.cut(base, cutter)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top", angle=30)