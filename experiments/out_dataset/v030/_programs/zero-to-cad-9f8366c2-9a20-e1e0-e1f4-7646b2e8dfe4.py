import sand3d as s3d

SMALL_RADIUS = 15.0
LARGE_RADIUS = 35.0
BODY_HEIGHT = 25.0
FLANGE_THICKNESS = 8.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 12.0
VENT_SLOT_DEPTH = FLANGE_THICKNESS + 2.0
CHAMFER_DISTANCE = 1.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 3.0
RIB_OFFSET = 5.0
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_OFFSET = 10.0

body = s3d.cone("Body", SMALL_RADIUS * 2, BODY_HEIGHT, d2=LARGE_RADIUS * 2)
flange = s3d.at(s3d.cylinder("Flange", LARGE_RADIUS * 2, FLANGE_THICKNESS), z=BODY_HEIGHT)
s3d.join(body, flange)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(body, boss)
s3d.pocket(body, s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), depth=VENT_SLOT_DEPTH, on=s3d.bbox(body, "+Z"))
s3d.hole(body, MOUNTING_HOLE_DIAMETER, on=s3d.ring(4, MOUNTING_HOLE_OFFSET))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH)
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")
ribs = s3d.at(rib, on=[s3d.Frame((LARGE_RADIUS - RIB_OFFSET, 0, 0)), s3d.Frame((0, LARGE_RADIUS - RIB_OFFSET, 0)), s3d.Frame((-(LARGE_RADIUS - RIB_OFFSET), 0, 0)), s3d.Frame((0, -(LARGE_RADIUS - RIB_OFFSET), 0))], z=BODY_HEIGHT + FLANGE_THICKNESS)
s3d.join(body, ribs)