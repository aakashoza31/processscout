import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 8.0
HOLE_RADIUS = 4.0
HOLE_DEPTH = 4.0
HOLE_RING_RADIUS = 30.0
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 3.0
RIB_HEIGHT = 2.0
RIB_CLEARANCE = 10.0
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.ring(8, HOLE_RING_RADIUS).offset(PLATE_THICKNESS))
rib_length = PLATE_WIDTH - 2 * RIB_CLEARANCE
rib_x = PLATE_LENGTH / 2 - RIB_THICKNESS / 2 - RIB_CLEARANCE
rib_profile = s3d.rect(RIB_THICKNESS, rib_length, chamfer=CHAMFER_DISTANCE)
ribs = s3d.at(s3d.extrude("rib", rib_profile, RIB_HEIGHT), x=-rib_x, z=-RIB_HEIGHT)
rib_other = s3d.at(s3d.extrude("rib", rib_profile, RIB_HEIGHT), x=rib_x, z=-RIB_HEIGHT)
s3d.join(plate, ribs, rib_other)