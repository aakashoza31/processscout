import sand3d as s3d

OUTER_DIAMETER = 100
RIM_WIDTH = 8
RIM_THICKNESS = 4
DISC_THICKNESS = 10
HUB_DIAMETER = 20
CENTRAL_BORE_DIAMETER = 10
RIB_COUNT = 4
RIB_WIDTH = 6
RIB_HEIGHT = 30
RIB_EXTRUDE = 2
HOLE_DIAMETER = 5
HOLE_DEPTH = 3.5
HOLE_COUNT = 12
CHAMFER_SIZE = 0.5

base = s3d.cylinder("Impeller", OUTER_DIAMETER, RIM_THICKNESS)
upper = s3d.at(s3d.cylinder("Upper disc", OUTER_DIAMETER - 2 * RIM_WIDTH, DISC_THICKNESS - RIM_THICKNESS), z=RIM_THICKNESS)
s3d.join(base, upper)
s3d.hole(base, CENTRAL_BORE_DIAMETER)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_EXTRUDE), z=DISC_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, HUB_DIAMETER / 2 + RIB_HEIGHT / 2))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=30)