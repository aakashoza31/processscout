import sand3d as s3d

JAW_LENGTH = 60.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 6.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 10.0
FILLET_RADIUS = 3.0
PIN_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0
CHAMFER_DIST = 1.5
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0

plate = s3d.at(s3d.extrude("Jaw", s3d.rect(JAW_LENGTH, JAW_WIDTH, chamfer=CHAMFER_DIST), JAW_THICKNESS), z=0)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=JAW_THICKNESS / 2)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(plate, boss)
s3d.hole(plate, PIN_HOLE_DIAMETER)
mount_frames = [s3d.Frame((-MOUNT_HOLE_SPACING / 2, 0, JAW_THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((MOUNT_HOLE_SPACING / 2, 0, JAW_THICKNESS / 2), normal=(0, 1, 0))]
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mount_frames)