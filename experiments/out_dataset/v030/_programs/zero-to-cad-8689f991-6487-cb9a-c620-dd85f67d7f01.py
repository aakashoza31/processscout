import sand3d as s3d

OUTER_DIAMETER = 60
LENGTH = 80
BORE_DIAMETER = 20
RIB_HEIGHT = 4
RIB_WIDTH = 6
RIB_COUNT = 6
CHAMFER_SIZE = 2

base = s3d.at(s3d.cylinder("Result", OUTER_DIAMETER, LENGTH), z=LENGTH / 2)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
s3d.hole(base, BORE_DIAMETER)
ribs = s3d.at(s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, LENGTH), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2), y=-RIB_WIDTH / 2)
s3d.join(base, ribs)