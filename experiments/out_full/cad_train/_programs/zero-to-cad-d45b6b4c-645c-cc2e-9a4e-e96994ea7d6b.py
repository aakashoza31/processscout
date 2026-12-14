import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 50.0
THICKNESS = 10.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = OVERALL_LENGTH * 0.6
HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = THICKNESS * 0.7
CHAMFER_DISTANCE = 1.0
WALL_THICKNESS = 4.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 15.0
SEAT_DEPTH = THICKNESS * 0.4
RIB_THICKNESS = 2.0
RIB_HEIGHT = THICKNESS * 0.6
RIB_LENGTH = OVERALL_WIDTH * 0.4

plate = s3d.extrude("plate", s3d.poly([(-39, -25), (39, -25), (40, -24), (40, 24), (39, 25), (-39, 25), (-40, 24), (-40, -24)]), THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=plate.face("top"))
s3d.pocket(plate, s3d.circle(HOLE_DIAMETER + 2 * WALL_THICKNESS), depth=SEAT_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.circle(HOLE_DIAMETER), depth=BLIND_HOLE_DEPTH, on=plate.face("top"))
rib = s3d.box("rib", RIB_HEIGHT, RIB_LENGTH, RIB_THICKNESS)
ribs = s3d.at(rib, x=-(OVERALL_LENGTH / 2 + RIB_HEIGHT / 2), z=(THICKNESS - RIB_THICKNESS) / 2)
ribs = s3d.join(ribs, s3d.at(s3d.copy(rib), x=(OVERALL_LENGTH / 2 + RIB_HEIGHT / 2), z=(THICKNESS - RIB_THICKNESS) / 2))
s3d.join(plate, ribs)