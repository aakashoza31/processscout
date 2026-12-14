import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 5.0
RECESS_DIAMETER = 30.0
RECESS_DEPTH = 10.0
FILLET_RADIUS = 1.0
THREAD_DIAMETER = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_RADIUS = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
RIB_HEIGHT = 3.0
RIB_WIDTH = 2.0
RIB_COUNT = 8
RIB_OFFSET_Z = HEIGHT / 2

base = s3d.cylinder("base", OUTER_DIAMETER, HEIGHT)
recess = s3d.at(s3d.cylinder("recess", RECESS_DIAMETER, RECESS_DEPTH), z=HEIGHT - RECESS_DEPTH)
s3d.fillet(recess, FILLET_RADIUS, edges="bottom")
base = s3d.cut(base, recess)
s3d.hole(base, THREAD_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_RADIUS))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, WALL_THICKNESS, RIB_HEIGHT), z=RIB_OFFSET_Z - RIB_HEIGHT / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2 + RIB_WIDTH / 2))
s3d.join(base, ribs)
