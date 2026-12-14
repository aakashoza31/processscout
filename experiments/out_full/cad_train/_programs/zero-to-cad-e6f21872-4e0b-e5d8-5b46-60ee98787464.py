import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
CAVITY_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS - 5.0
CAVITY_DEPTH = OUTER_DEPTH - 2 * WALL_THICKNESS - 5.0
CAVITY_HEIGHT = OUTER_HEIGHT - WALL_THICKNESS - 3.0
GRILL_SLOT_WIDTH = CAVITY_WIDTH - 10.0
GRILL_SLOT_HEIGHT = 5.0
GRILL_HOLE_DIA = 2.0
GRILL_ROWS = 4
GRILL_COLS = 6
COUNTERBORE_DIA = 6.0
COUNTERBORE_DEPTH = 4.0
CONNECTOR_HOLE_DIA = 3.0
CONNECTOR_HOLE_DEPTH = 8.0
MOUNT_HOLE_DIA = 3.0
RIB_THICKNESS = 2.0
VERTICAL_CHAMFER = 1.0
CUTTER_EXTRA = WALL_THICKNESS
CAVITY_FLOOR_Z = OUTER_HEIGHT - CAVITY_HEIGHT
GRILL_SPACING = GRILL_HOLE_DIA * 1.5
BOSS_Y = -(CAVITY_DEPTH / 2 - 10.0)
MOUNT_HOLE_DEPTH = 5.0

base = s3d.box("enclosure", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
s3d.chamfer(base, VERTICAL_CHAMFER, edges="side", angle=20.0)
s3d.pocket(base, s3d.rect(CAVITY_WIDTH, CAVITY_DEPTH), depth=CAVITY_HEIGHT, on=base.face("top"))
slot = s3d.box("grill_slot", GRILL_SLOT_WIDTH, WALL_THICKNESS + CUTTER_EXTRA, GRILL_SLOT_HEIGHT)
slot = s3d.at(slot, y=OUTER_DEPTH / 2, z=OUTER_HEIGHT / 2 - GRILL_SLOT_HEIGHT / 2)
s3d.cut(base, slot)
grill_frames = s3d.grid(GRILL_COLS, GRILL_ROWS, GRILL_SPACING, GRILL_SPACING).move(y=OUTER_DEPTH / 2, z=OUTER_HEIGHT / 2)
hole_tool = s3d.cylinder("grill_hole_tool", GRILL_HOLE_DIA, WALL_THICKNESS + 2 * CUTTER_EXTRA)
hole_tool = s3d.at(hole_tool, rx=90)
s3d.cut(base, s3d.at(hole_tool, on=grill_frames))
boss = s3d.cylinder("boss", COUNTERBORE_DIA, COUNTERBORE_DEPTH)
boss = s3d.at(boss, x=0, y=BOSS_Y, z=CAVITY_FLOOR_Z)
s3d.join(base, boss)
connector = s3d.cylinder("connector", CONNECTOR_HOLE_DIA, CONNECTOR_HOLE_DEPTH + CUTTER_EXTRA)
connector = s3d.at(connector, x=0, y=BOSS_Y, z=CAVITY_FLOOR_Z)
s3d.cut(base, connector)
s3d.hole(base, COUNTERBORE_DIA, depth=COUNTERBORE_DEPTH + CUTTER_EXTRA, on=s3d.Frame((0, BOSS_Y, CAVITY_FLOOR_Z)))
s3d.hole(base, MOUNT_HOLE_DIA, depth=MOUNT_HOLE_DEPTH + CUTTER_EXTRA, on=s3d.grid(2, 2, CAVITY_WIDTH, CAVITY_DEPTH))
rib_a = s3d.box("longitudinal_rib", CAVITY_WIDTH - 10.0, RIB_THICKNESS, CAVITY_HEIGHT)
rib_a = s3d.at(rib_a, z=WALL_THICKNESS)
rib_b = s3d.box("transverse_rib", RIB_THICKNESS, CAVITY_DEPTH - 10.0, CAVITY_HEIGHT)
rib_b = s3d.at(rib_b, z=WALL_THICKNESS)
s3d.join(base, rib_a, rib_b)