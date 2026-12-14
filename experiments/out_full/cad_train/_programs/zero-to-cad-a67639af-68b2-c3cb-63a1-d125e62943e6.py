import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 6.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0
RIB_COUNT = 8
BLIND_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = 4.0
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("Flange", s3d.circle(OUTER_DIAMETER), THICKNESS)
inner = s3d.cylinder("bore tool", INNER_DIAMETER, THICKNESS)
base = s3d.cut(base, inner)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2))
ribs = s3d.at(ribs, z=THICKNESS)
s3d.join(base, ribs)