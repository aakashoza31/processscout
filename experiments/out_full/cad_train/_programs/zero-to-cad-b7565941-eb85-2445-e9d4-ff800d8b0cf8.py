import sand3d as s3d
BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
THROUGH_HOLE_DIA = 10.0
RIM_CHAMFER = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
MOUNT_HOLE_OFFSET = 25.0
COUNTERSINK_DIA = 10.0
COUNTERSINK_ANGLE = 82.0
FILLET_RADIUS = 0.5
POCKET_MARGIN = 10.0
POCKET_DEPTH = 3.0
plate = s3d.extrude("Plate", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=RIM_CHAMFER), BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(plate, boss)
rib_length = BASE_WIDTH - 2 * RIB_SPACING
ribs_x = s3d.at(s3d.box("RibX", RIB_WIDTH, rib_length, RIB_HEIGHT), x=-(BASE_WIDTH / 2 - RIB_WIDTH / 2), z=-RIB_HEIGHT)
ribs_x2 = s3d.at(s3d.box("RibX2", RIB_WIDTH, rib_length, RIB_HEIGHT), x=BASE_WIDTH / 2 - RIB_WIDTH / 2, z=-RIB_HEIGHT)
ribs_y = s3d.at(s3d.box("RibY", rib_length, RIB_WIDTH, RIB_HEIGHT), y=-(BASE_LENGTH / 2 - RIB_WIDTH / 2), z=-RIB_HEIGHT)
ribs_y2 = s3d.at(s3d.box("RibY2", rib_length, RIB_WIDTH, RIB_HEIGHT), y=BASE_LENGTH / 2 - RIB_WIDTH / 2, z=-RIB_HEIGHT)
s3d.join(plate, ribs_x, ribs_x2, ribs_y, ribs_y2)
s3d.hole(plate, THROUGH_HOLE_DIA)
s3d.hole(plate, COUNTERSINK_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
