import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
EDGE_MARGIN = 8.0
CHAMFER_SIZE = 0.5
RIB_SPACING = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 12.0
MOUNT_HOLE_DIA = 4.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 10.0
COUNTERBORE_DIA = 6.0
COUNTERBORE_DEPTH = 5.0
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * EDGE_MARGIN, PLATE_WIDTH - 2 * EDGE_MARGIN))
slot_tools = s3d.at(s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS), on=s3d.grid(2, 1, 2 * (PLATE_LENGTH / 2 - SLOT_OFFSET - SLOT_LENGTH / 2), 0))
s3d.cut(plate, slot_tools)
rib_count = int(((PLATE_WIDTH - 2 * EDGE_MARGIN + RIB_SPACING) // RIB_SPACING))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(PLATE_LENGTH - 2 * EDGE_MARGIN, RIB_WIDTH), RIB_HEIGHT), on=s3d.grid(1, rib_count, 0, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
boss = s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT)
s3d.hole(boss, COUNTERBORE_DIA, depth=COUNTERBORE_DEPTH, on=(0, 0))
s3d.join(plate, boss)