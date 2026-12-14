import sand3d as s3d

OUTER_RADIUS = 30.0
RAIL_HEIGHT = 60.0
WALL_THICKNESS = 4.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 20.0
CHAMFER_DISTANCE = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
SLOT_WIDTH = 6.0
SLOT_CUT_DEPTH = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 15.0
RIB_SPACING = 12.0
RIB_COUNT = 3

base = s3d.extrude("rail", s3d.polygon(6, 2 * OUTER_RADIUS), RAIL_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
# The boss lies entirely inside the base outline and is therefore not an added feature.
# The opening cuts into the +X flat, centred at mid-height.
slot_length = RAIL_HEIGHT - 2 * WALL_THICKNESS + WALL_THICKNESS
slot = s3d.at(s3d.box("slot", slot_length, SLOT_CUT_DEPTH, SLOT_WIDTH), x=OUTER_RADIUS / 2 - slot_length / 2, z=RAIL_HEIGHT / 2 - SLOT_WIDTH / 2)
s3d.cut(base, slot)
# Three shallow ribs fuse into the lower region of the hexagonal body.
ribs = [s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), x=OUTER_RADIUS - SLOT_CUT_DEPTH - RIB_THICKNESS / 2, y=-SLOT_WIDTH / 2 + RIB_SPACING * (i + 0.5), z=0) for i in range(RIB_COUNT)]
s3d.join(base, ribs)
# Cross-drilled along X. The source's workplane offset puts holes at z=45 and z=15.
hole_length = 2 * OUTER_RADIUS + WALL_THICKNESS
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.Frame((hole_length / 2, 0, RAIL_HEIGHT / 2 + MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0)))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.Frame((hole_length / 2, 0, RAIL_HEIGHT / 2 - MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0)))