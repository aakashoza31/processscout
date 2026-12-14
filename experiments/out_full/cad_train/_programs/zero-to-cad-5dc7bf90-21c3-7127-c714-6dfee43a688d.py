import sand3d as s3d
OUTER_DIAMETER = 100.0
INNER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
RING_WIDTH = 20.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
NUM_SLOTS = 8
CHAMFER_SIZE = 1.0
spacer = s3d.cylinder("spacer", OUTER_DIAMETER, RING_WIDTH)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, RING_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
spacer = s3d.cut(spacer, cavity)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
spacer = s3d.join(spacer, boss)
slot_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, RING_WIDTH + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
slot_frames = s3d.ring(NUM_SLOTS, slot_radius)
spacer = s3d.cut(spacer, s3d.at(slot, on=slot_frames))
s3d.chamfer(spacer, CHAMFER_SIZE, edges="top")