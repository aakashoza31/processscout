import sand3d as s3d

OUTER_DIAMETER = 30.0
RIM_WIDTH = 5.0
BASE_THICKNESS = 3.0
RIM_HEIGHT = 2.0
PILOT_HOLE_DIAMETER = 4.0
PILOT_COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_DEPTH = 1.5
RIB_LENGTH = 12.0
RIB_WIDTH = 2.0
RIB_THICKNESS = 1.0
RIB_OFFSET = 10.0
CHAMFER_DISTANCE = 0.5

base = s3d.at(s3d.cylinder("base", OUTER_DIAMETER, BASE_THICKNESS), z=RIB_THICKNESS)
rim = s3d.extrude("rim", s3d.circle(OUTER_DIAMETER), RIM_HEIGHT)
inner = s3d.at(s3d.extrude("rim opening", s3d.circle(OUTER_DIAMETER - 2 * RIM_WIDTH), RIM_HEIGHT + 2 * CHAMFER_DISTANCE), z=-CHAMFER_DISTANCE)
s3d.cut(rim, inner)
s3d.chamfer(rim, CHAMFER_DISTANCE, edges="top", angle=30)
rim = s3d.at(rim, z=BASE_THICKNESS + RIB_THICKNESS)
s3d.join(base, rim)
ribs = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS), on=s3d.grid(2, 1, 2 * RIB_OFFSET))
s3d.join(base, ribs)
s3d.hole(base, PILOT_HOLE_DIAMETER, on=(0, 0))