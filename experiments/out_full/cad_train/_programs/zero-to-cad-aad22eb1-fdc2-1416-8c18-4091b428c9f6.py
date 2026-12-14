import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
HEIGHT = 20.0
WALL_THICKNESS = 5.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 60.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
RIB_THICKNESS = 6.0

base = s3d.at(s3d.box("channel", WIDTH, HEIGHT, LENGTH), z=WALL_THICKNESS)
pocket = s3d.at(s3d.box("channel_pocket", HEIGHT - 2 * WALL_THICKNESS, WIDTH, LENGTH + 2 * WALL_THICKNESS), y=-HEIGHT / 2 + (WIDTH - WALL_THICKNESS) / 2, z=WALL_THICKNESS)
s3d.cut(base, pocket)
slot = s3d.at(s3d.box("top_slot", SLOT_LENGTH, SLOT_WIDTH, WALL_THICKNESS * 2), z=LENGTH - WALL_THICKNESS)
s3d.cut(base, slot)
rib = s3d.at(s3d.box("reinforcement_rib", LENGTH - 2 * WALL_THICKNESS, RIB_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), y=WIDTH / 2 - WALL_THICKNESS / 2, z=0)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
