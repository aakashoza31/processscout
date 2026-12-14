import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 10.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
CLEARANCE_HOLE_DIA = 6.0
VENT_HOLE_DIA = 2.0
VENT_COUNT = 5
CHAMFER_DIST = 0.5

base = s3d.box("base", LENGTH, WIDTH, THICKNESS)
rib = s3d.at(s3d.box("rib", LENGTH, RIB_THICKNESS, RIB_HEIGHT), z=THICKNESS)
s3d.join(base, rib)
s3d.hole(base, CLEARANCE_HOLE_DIA, on=(20, 0))
s3d.hole(base, VENT_HOLE_DIA, depth=RIB_HEIGHT + 0.1, on=s3d.grid(VENT_COUNT, 1, (LENGTH - 20.0) / (VENT_COUNT - 1)))
s3d.chamfer(base, CHAMFER_DIST, edges="side")