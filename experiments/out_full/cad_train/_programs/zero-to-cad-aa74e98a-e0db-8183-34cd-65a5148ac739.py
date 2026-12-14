import sand3d as s3d

OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 10.0
HOLE_DIAMETER = 8.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_CIRCLE_RADIUS = 30.0
BOSS_BASE_RADIUS = 20.0
BOSS_HEIGHT = 30.0
FILLET_RADIUS = 1.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 3.0
RIB_SPACING = 20.0

base = s3d.at(s3d.cylinder("Parametric flange", OUTER_DIAMETER, FLANGE_THICKNESS), z=5)
s3d.hole(base, HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_CIRCLE_RADIUS))
boss = s3d.cone("Boss", 2 * BOSS_BASE_RADIUS, BOSS_HEIGHT, d2=HOLE_DIAMETER)
boss = s3d.at(boss, z=FLANGE_THICKNESS + 5)
s3d.fillet(boss, FILLET_RADIUS, edges="all")
s3d.join(base, boss)
rib_length = OUTER_DIAMETER - 2 * RIB_SPACING
ribs = [s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), x=RIB_SPACING, z=0),
        s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), x=-RIB_SPACING, z=0),
        s3d.at(s3d.box("Rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), y=RIB_SPACING, z=0),
        s3d.at(s3d.box("Rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), y=-RIB_SPACING, z=0)]
s3d.join(base, ribs)