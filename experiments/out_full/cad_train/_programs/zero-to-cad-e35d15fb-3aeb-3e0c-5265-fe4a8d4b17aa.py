import sand3d as s3d
LENGTH = 80.0
WIDTH = 30.0
HEIGHT = 15.0
WALL_THICKNESS = 2.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
RIB_LENGTH = (WIDTH / 2) - WALL_THICKNESS
part = s3d.extrude("Part", s3d.rect(LENGTH, WIDTH), HEIGHT)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")
s3d.cut(part, s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, HEIGHT + 2.0), z=-1.0))
ribs = s3d.at(s3d.box("side ribs", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), y=WIDTH / 2 + RIB_LENGTH / 2, z=HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(part, ribs, s3d.transform(s3d.copy(ribs), mirror="y"))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="bottom")