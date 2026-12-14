import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
HOUSING_HEIGHT = 60.0
INLET_DIAMETER = 30.0
OUTLET_DIAMETER = 24.0
INLET_CENTER_HEIGHT = 20.0
OUTLET_CENTER_HEIGHT = 40.0
INLET_LENGTH = 20.0
OUTLET_LENGTH = 25.0
BOTTOM_FILLET_RADIUS = 2.0
SHAFT_DIAMETER = 16.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
BOSS_HEIGHT = 3.0
BOSS_EXTRA_RADIUS = 1.0

outer_radius = OUTER_DIAMETER / 2 + WALL_THICKNESS
inner_radius = OUTER_DIAMETER / 2
housing = s3d.cylinder("housing", 2 * outer_radius, HOUSING_HEIGHT)
s3d.cut(housing, s3d.at(s3d.cylinder("cavity", 2 * inner_radius, HOUSING_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
s3d.hole(housing, SHAFT_DIAMETER, depth=HOUSING_HEIGHT + 2 * WALL_THICKNESS)
s3d.hole(housing, INLET_DIAMETER, depth=INLET_LENGTH, on=s3d.Frame((outer_radius - WALL_THICKNESS / 2, INLET_LENGTH / 2, INLET_CENTER_HEIGHT), normal=(0, 1, 0)))
s3d.hole(housing, OUTLET_DIAMETER, depth=OUTLET_LENGTH, on=s3d.Frame((-(outer_radius - WALL_THICKNESS / 2), OUTLET_LENGTH / 2, OUTLET_CENTER_HEIGHT), normal=(0, 1, 0)))
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))
boss = s3d.cylinder("bottom boss", 2 * (outer_radius + BOSS_EXTRA_RADIUS), BOSS_HEIGHT)
s3d.join(housing, boss)
