import sand3d as s3d

PLATE_RADIUS = 30.0
PLATE_HEIGHT = 10.0
PLATE_TAB_WIDTH = 18.0
PLATE_TAB_LENGTH = 12.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
BOSS_RECESS_RADIUS = 6.0
BOSS_RECESS_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_RADIUS = 22.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 0.5

plate = s3d.cylinder("Plate", PLATE_RADIUS * 2, PLATE_HEIGHT)
tab = s3d.at(s3d.box("Tab", PLATE_TAB_WIDTH, PLATE_TAB_LENGTH, PLATE_HEIGHT), x=PLATE_RADIUS)
s3d.join(plate, tab)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, BOSS_RECESS_RADIUS * 2, depth=BOSS_RECESS_DEPTH, on=s3d.bbox(plate, "+Z"))
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS))