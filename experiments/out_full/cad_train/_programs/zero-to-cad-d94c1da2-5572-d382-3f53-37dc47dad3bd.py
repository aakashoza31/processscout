import sand3d as s3d
HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 50.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 4.0
SHAFT_DIAMETER = 12.0
PORT_DIAMETER = 20.0
PORT_OFFSET = 10.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.5
BOSS_RADIUS = 15.0
BOSS_LENGTH = 30.0
housing = s3d.box("Housing", HOUSING_WIDTH, HOUSING_LENGTH, HOUSING_HEIGHT)
s3d.fillet(housing, FILLET_RADIUS, edges="side")
s3d.hole(housing, SHAFT_DIAMETER)
port = s3d.cylinder("Port cutter", PORT_DIAMETER, WALL_THICKNESS * 3)
port = s3d.at(port, y=-HOUSING_LENGTH / 2 + WALL_THICKNESS * 1.5, z=0, rx=90)
s3d.cut(housing, port)
mount = s3d.cylinder("Mount cutter", MOUNT_HOLE_DIA, HOUSING_WIDTH + 2 * WALL_THICKNESS)
mount = s3d.at(mount, y=-MOUNT_HOLE_SPACING / 2, z=0, ry=90)
mount2 = s3d.at(s3d.copy(mount), y=MOUNT_HOLE_SPACING)
s3d.cut(housing, mount, mount2)
boss = s3d.cylinder("End boss", BOSS_RADIUS * 2, BOSS_LENGTH)
boss = s3d.at(boss, y=HOUSING_LENGTH / 2 - BOSS_LENGTH / 2)
s3d.join(housing, boss)
s3d.chamfer(housing, CHAMFER_DISTANCE, angle=45)
