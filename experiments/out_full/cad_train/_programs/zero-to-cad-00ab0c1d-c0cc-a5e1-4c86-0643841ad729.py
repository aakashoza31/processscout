import sand3d as s3d
HOUSING_OUTER_RADIUS = 45.0
WALL_THICKNESS = 7.0
HOUSING_INNER_RADIUS = HOUSING_OUTER_RADIUS - WALL_THICKNESS
HOUSING_HEIGHT = 60.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 15.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 30.0
SLOT_DEPTH = WALL_THICKNESS + 2.0
SLOT_CENTER_Z = HOUSING_HEIGHT * 0.5
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 25.0
MOUNT_HOLE_OFFSET = 10.0
EXTERNAL_BOSS_RADIUS = 8.0
EXTERNAL_BOSS_HEIGHT = 10.0
WALL_CLEARANCE = WALL_THICKNESS + 2.0
HOLE_LENGTH = WALL_THICKNESS + 2.0
housing = s3d.at(s3d.cylinder("housing", HOUSING_OUTER_RADIUS * 2, HOUSING_HEIGHT), x=-4.0)
s3d.fillet(housing, FILLET_RADIUS, edges="top")
cavity = s3d.at(s3d.cylinder("interior cavity", HOUSING_INNER_RADIUS * 2, HOUSING_HEIGHT), x=-4.0, z=WALL_THICKNESS)
s3d.cut(housing, cavity)
boss = s3d.at(s3d.cylinder("central boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=-4.0)
s3d.join(housing, boss)
slot = s3d.at(s3d.box("side access slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT), x=HOUSING_OUTER_RADIUS-4.0, z=SLOT_CENTER_Z-SLOT_HEIGHT/2)
s3d.cut(housing, slot)
side_frames = s3d.ring(2, HOUSING_INNER_RADIUS + WALL_THICKNESS / 2, start=0, angle=180).move(x=-4.0, z=MOUNT_HOLE_OFFSET)
side_frames_later = s3d.ring(2, HOUSING_INNER_RADIUS + WALL_THICKNESS / 2, start=0, angle=180).move(x=-4.0, z=MOUNT_HOLE_OFFSET + MOUNT_HOLE_SPACING)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=side_frames, depth=HOLE_LENGTH)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=side_frames_later, depth=HOLE_LENGTH)
external = s3d.at(s3d.cylinder("external boss", EXTERNAL_BOSS_RADIUS*2, EXTERNAL_BOSS_HEIGHT), x=HOUSING_OUTER_RADIUS-4.0, z=HOUSING_HEIGHT-EXTERNAL_BOSS_HEIGHT)
s3d.join(housing, external)
s3d.chamfer(housing, CHAMFER_DISTANCE, edges="bottom")