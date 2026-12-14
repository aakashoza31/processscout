import sand3d as s3d

COLLAR_LENGTH = 20.0
PILOT_DIAMETER = 30.0
WALL_THICKNESS = 5.0
OUTER_DIAMETER = PILOT_DIAMETER + 2 * WALL_THICKNESS
SET_SCREW_RADIUS = 4.0
RIB_COUNT = 12
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
CHAMFER_DISTANCE = 0.5

collar = s3d.at(s3d.tube("collar", OUTER_DIAMETER, PILOT_DIAMETER, COLLAR_LENGTH), z=COLLAR_LENGTH / 2)
s3d.hole(collar, 2 * SET_SCREW_RADIUS, on=s3d.Frame((0, (OUTER_DIAMETER / 2 + PILOT_DIAMETER / 2) / 2, COLLAR_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
rib = s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, COLLAR_LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - RIB_HEIGHT / 2))
s3d.join(collar, ribs)
s3d.chamfer(collar, CHAMFER_DISTANCE, edges="top")