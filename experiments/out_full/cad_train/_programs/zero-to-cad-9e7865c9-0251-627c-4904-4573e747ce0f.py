import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
PLATE_CHAMFER = 0.5
MOUNT_HOLE_DIA = 3.0
MOUNT_OFFSET = 10.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 12.0
CLEARANCE_HOLE_DIA = 4.0
BOSS_FILLET = 0.3
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 3.0
BOSS_SIDES = 6
BOOLEAN_OVERLAP = RIB_THICKNESS
plate = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=PLATE_CHAMFER), PLATE_THICKNESS)
plate = s3d.at(plate, z=RIB_HEIGHT)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_OFFSET, PLATE_WIDTH - 2 * MOUNT_OFFSET))
vertical_rib = s3d.box("VerticalRib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT + BOOLEAN_OVERLAP)
horizontal_rib = s3d.box("HorizontalRib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT + BOOLEAN_OVERLAP)
s3d.join(plate, vertical_rib, horizontal_rib)
boss = s3d.extrude("Boss", s3d.polygon(BOSS_SIDES, 2 * BOSS_RADIUS), BOSS_HEIGHT)
boss = s3d.fillet(boss, BOSS_FILLET, edges="all")
boss = s3d.at(boss, z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, CLEARANCE_HOLE_DIA, on=(0, 0))