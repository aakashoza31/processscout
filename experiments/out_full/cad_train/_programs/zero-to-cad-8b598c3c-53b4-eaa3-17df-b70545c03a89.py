import sand3d as s3d

OUTER_DIAMETER = 80
PLATE_THICKNESS = 8
BOSS_DIAMETER = 30
BOSS_HEIGHT = 10
SLIT_WIDTH = 4
SLIT_LENGTH = 30
SLIT_COUNT = 8
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_RADIUS = 30
HOLE_COUNT = 4
CUTTER_EXTRA_DEPTH = PLATE_THICKNESS + BOSS_HEIGHT

plate = s3d.extrude("plate", s3d.polygon(8, OUTER_DIAMETER), PLATE_THICKNESS, on=s3d.Frame().turn(rz=22.5))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
slit = s3d.at(s3d.box("slit cutter", SLIT_WIDTH, SLIT_LENGTH, CUTTER_EXTRA_DEPTH), z=0)
s3d.cut(plate, s3d.at(slit, on=s3d.ring(SLIT_COUNT, BOSS_DIAMETER / 2 + SLIT_LENGTH / 2).turn(rz=90)))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, MOUNT_HOLE_RADIUS))