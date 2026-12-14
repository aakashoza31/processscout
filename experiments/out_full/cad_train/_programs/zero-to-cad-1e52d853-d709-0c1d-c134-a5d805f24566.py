import sand3d as s3d

MAX_DIMENSION = 100.0
PLATE_OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_EMBED = 0.2
BOSS_OUTER_RADIUS = 12.0
BOSS_HEIGHT = 3.0
CENTRAL_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_RADIUS = 30.0
MOUNT_HOLE_COUNT = 4
CHAMFER_SIZE = 0.5

rib_depth = RIB_HEIGHT + RIB_EMBED
plate = s3d.at(s3d.cylinder("plate", PLATE_OUTER_DIAMETER, PLATE_THICKNESS), z=40.2)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_OUTER_RADIUS, BOSS_HEIGHT), z=45.2)
s3d.join(plate, boss)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
rib = s3d.extrude("peripheral rib", s3d.rect(RIB_WIDTH, rib_depth), PLATE_OUTER_DIAMETER, on=s3d.Frame((PLATE_OUTER_DIAMETER / 2, -8.6, 0)))
s3d.chamfer(rib, CHAMFER_SIZE)
s3d.join(plate, rib)