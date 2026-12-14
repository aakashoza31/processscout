import sand3d as s3d

HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 40.0
HOUSING_HEIGHT = 20.0
SHAFT_DIAMETER = 20.0
CAVITY_WIDTH = 30.0
CAVITY_DEPTH = 15.0
CAVITY_HEIGHT = 12.0
CAVITY_OFFSET_FROM_WALL = 5.0
INLET_DIAMETER = 8.0
MOUNTING_HOLE_DIAMETER = 6.0
MOUNTING_HOLE_SPACING = 30.0
WALL_THICKNESS = 5.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 4.0
CHANNEL_WIDTH = 4.0
CHANNEL_DEPTH = 6.0

x_offset = HOUSING_WIDTH / 2 - CAVITY_OFFSET_FROM_WALL - CAVITY_WIDTH / 2
mount_hole_x = HOUSING_WIDTH / 2 - WALL_THICKNESS - MOUNTING_HOLE_DIAMETER / 2
cutter_extra = CHAMFER_SIZE * 2
housing = s3d.box("Housing", HOUSING_WIDTH, HOUSING_LENGTH, HOUSING_HEIGHT)
s3d.chamfer(housing, CHAMFER_SIZE)
s3d.hole(housing, SHAFT_DIAMETER)
cavity = s3d.box("Cavity tool", CAVITY_WIDTH, CAVITY_DEPTH, CAVITY_HEIGHT + cutter_extra)
cavity = s3d.at(cavity, x=x_offset, z=HOUSING_HEIGHT - CAVITY_HEIGHT)
s3d.cut(housing, cavity)
inlet = s3d.cylinder("Inlet tool", INLET_DIAMETER, HOUSING_WIDTH + cutter_extra * 2)
inlet = s3d.at(inlet, x=-(HOUSING_WIDTH + cutter_extra * 2) / 2, y=-CAVITY_WIDTH / 2, z=HOUSING_HEIGHT / 2, ry=90)
s3d.cut(housing, inlet)
s3d.hole(housing, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * mount_hole_x, MOUNTING_HOLE_SPACING))
rib = s3d.box("Top rib", RIB_WIDTH, HOUSING_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, z=HOUSING_HEIGHT)
s3d.join(housing, rib)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, x=x_offset, z=HOUSING_HEIGHT + RIB_HEIGHT)
s3d.join(housing, boss)
channel_length = HOUSING_HEIGHT / 2 + cutter_extra
channel = s3d.box("Side channel tool", channel_length, CHANNEL_WIDTH, CHANNEL_DEPTH)
channel = s3d.at(channel, x=-HOUSING_WIDTH / 2 + channel_length / 2, y=-CAVITY_WIDTH / 2, z=HOUSING_HEIGHT / 2 - CAVITY_DEPTH / 2 - CHANNEL_DEPTH / 2)
s3d.cut(housing, channel)