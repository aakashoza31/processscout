import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
RIB_HEIGHT = 4.0
RIB_WIDTH = 5.0
RIB_DEPTH = 5.0
RIB_SPACING = 12.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_HEIGHT = 8.0
VENT_SLOT_SPACING = 10.0

chute = s3d.extrude("Chute", s3d.rect(CHUTE_LENGTH, CHUTE_WIDTH, chamfer=CHAMFER_SIZE), CHUTE_HEIGHT)
s3d.pocket(chute, s3d.rect(CHUTE_LENGTH - 2 * WALL_THICKNESS, CHUTE_WIDTH - 2 * WALL_THICKNESS), CHUTE_HEIGHT - WALL_THICKNESS, on=chute.face("top"))
vent_count = max(1, int((CHUTE_HEIGHT - 2 * WALL_THICKNESS) / VENT_SLOT_SPACING))
vent_depth = WALL_THICKNESS + 0.02
vent = s3d.box("Vent cutter", vent_depth, VENT_SLOT_HEIGHT, VENT_SLOT_WIDTH)
vent_z0 = WALL_THICKNESS + VENT_SLOT_WIDTH / 2
vent_frames = [s3d.Frame((CHUTE_LENGTH / 2 - WALL_THICKNESS / 2 + vent_depth / 2, 0, vent_z0)), s3d.Frame((-CHUTE_LENGTH / 2 + WALL_THICKNESS / 2 + vent_depth / 2, 0, vent_z0)), s3d.Frame((CHUTE_LENGTH / 2 - WALL_THICKNESS / 2 + vent_depth / 2, 0, vent_z0 + VENT_SLOT_SPACING)), s3d.Frame((-CHUTE_LENGTH / 2 + WALL_THICKNESS / 2 + vent_depth / 2, 0, vent_z0 + VENT_SLOT_SPACING)), s3d.Frame((CHUTE_LENGTH / 2 - WALL_THICKNESS / 2 + vent_depth / 2, 0, vent_z0 + 2 * VENT_SLOT_SPACING)), s3d.Frame((-CHUTE_LENGTH / 2 + WALL_THICKNESS / 2 + vent_depth / 2, 0, vent_z0 + 2 * VENT_SLOT_SPACING))]
s3d.cut(chute, s3d.at(vent, on=vent_frames))
rib_count_x = max(1, int((CHUTE_LENGTH - 2 * WALL_THICKNESS) / RIB_SPACING))
rib_count_y = max(1, int((CHUTE_WIDTH - 2 * WALL_THICKNESS) / RIB_SPACING))
ribs = s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(rib_count_x, rib_count_y, RIB_SPACING, RIB_SPACING), z=WALL_THICKNESS)
s3d.join(chute, ribs)
