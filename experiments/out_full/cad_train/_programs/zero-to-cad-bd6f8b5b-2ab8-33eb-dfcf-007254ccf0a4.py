import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 20.0
RIB_WIDTH = 6.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 10.0
SLOT_SPACING = 12.0
NUM_SLOTS = 5

# Cross-section in Y/Z plane: floor and side walls; rib occupies the inner wall edge.
body = s3d.extrude("Chute", s3d.rect(CHUTE_LENGTH, CHUTE_WIDTH), CHUTE_HEIGHT)
# Cut cavity above the 2 mm floor, open across both ends and above the rim.
cavity = s3d.at(s3d.box("Cavity", CHUTE_LENGTH + 2 * WALL_THICKNESS, CHUTE_WIDTH - 2 * WALL_THICKNESS, CHUTE_HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
# Internal rib along the length at the negative-Y inner wall.
rib_y = -CHUTE_WIDTH / 2 + WALL_THICKNESS + RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", CHUTE_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=rib_y, z=WALL_THICKNESS)
s3d.join(body, rib)
# Slots cut through the bottom, on a five-position grid.
slots = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, 2 * WALL_THICKNESS), z=0)
s3d.cut(body, s3d.at(slots, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING)))
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")