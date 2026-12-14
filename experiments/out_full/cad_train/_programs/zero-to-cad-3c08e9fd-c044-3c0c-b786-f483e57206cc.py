import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 10.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 12.0
RIB_SPACING = 20.0
BOSS_OUTER_RADIUS = 20.0
BOSS_INNER_RADIUS = 10.0
BOSS_HEIGHT = 5.0
HOLE_DIAMETER = 10.5
HOLE_EDGE_DISTANCE = 12.0

plate = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, BASE_LENGTH / 2 - HOLE_EDGE_DISTANCE))
rib_count = int((BASE_LENGTH - RIB_SPACING) // (RIB_WIDTH + RIB_SPACING))
rib_pitch = RIB_WIDTH + RIB_SPACING
rib_origin = -BASE_LENGTH / 2 + RIB_SPACING + RIB_WIDTH / 2
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(rib_count, rib_count, rib_pitch, rib_pitch), x=rib_origin, y=rib_origin, z=-RIB_HEIGHT)
s3d.join(plate, ribs)
boss_profile = s3d.poly([(0, 0), (BOSS_INNER_RADIUS, 0), (BOSS_INNER_RADIUS, BOSS_HEIGHT), s3d.arc(through=(BOSS_OUTER_RADIUS, BOSS_HEIGHT / 2), to=(BOSS_OUTER_RADIUS, 0))])
boss = s3d.revolve("Boss", boss_profile)
s3d.at(boss, z=BASE_THICKNESS / 2)
s3d.join(plate, boss)