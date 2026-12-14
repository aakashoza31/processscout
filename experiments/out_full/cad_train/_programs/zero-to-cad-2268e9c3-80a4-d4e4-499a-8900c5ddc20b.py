import sand3d as s3d
PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
OUTER_CHAMFER = 0.8
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_COUNTER_SINK_DIA = 8.0
MOUNT_HOLE_COUNTER_SINK_DEPTH = 2.0
MOUNT_HOLE_OFFSET = 15.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 4.0
POCKET_TOP_WIDTH = 40.0
POCKET_BOTTOM_WIDTH = 20.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 6.0
POCKET_FILLET = 1.5
RIB_THICKNESS = 3.0
RIB_HEIGHT = 2.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 10.0
CLEARANCE_WIDTH = 20.0
CLEARANCE_LENGTH = 15.0
CLEARANCE_DEPTH = 2.0
base = s3d.box("parametric_part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
base = s3d.chamfer(base, OUTER_CHAMFER, angle=45)
base = s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET), csk=(MOUNT_HOLE_COUNTER_SINK_DIA, 90))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
base = s3d.join(base, boss)
pocket_profile = s3d.poly([(-POCKET_TOP_WIDTH / 2, POCKET_LENGTH / 2), (POCKET_TOP_WIDTH / 2, POCKET_LENGTH / 2), (POCKET_BOTTOM_WIDTH / 2, -POCKET_LENGTH / 2), (-POCKET_BOTTOM_WIDTH / 2, -POCKET_LENGTH / 2)])
pocket_tool = s3d.extrude("tapered_pocket", pocket_profile, POCKET_DEPTH)
base = s3d.cut(base, s3d.at(pocket_tool, z=PLATE_THICKNESS + BOSS_HEIGHT - POCKET_DEPTH))
rib_length_x = PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET
rib_length_y = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET
rib_x = s3d.at(s3d.box("horizontal_rib", rib_length_x, RIB_THICKNESS, RIB_HEIGHT), z=-RIB_HEIGHT)
rib_y = s3d.at(s3d.box("vertical_rib", RIB_THICKNESS, rib_length_y, RIB_HEIGHT), z=-RIB_HEIGHT)
base = s3d.join(base, rib_x, rib_y)
front_slot = s3d.at(s3d.box("front_slot", SLOT_LENGTH, PLATE_THICKNESS, SLOT_WIDTH), y=PLATE_WIDTH / 2 - PLATE_THICKNESS / 2)
back_slot = s3d.at(s3d.box("back_slot", SLOT_LENGTH, PLATE_THICKNESS, SLOT_WIDTH), y=-PLATE_WIDTH / 2 + PLATE_THICKNESS / 2)
base = s3d.cut(base, front_slot, back_slot)