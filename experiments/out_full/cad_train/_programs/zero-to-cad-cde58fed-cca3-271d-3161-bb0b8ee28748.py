import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 30
WALL_THICKNESS = 2
WIDTH = 20
RIB_HEIGHT = 5
RIB_WIDTH = 6
RIB_THICKNESS = 2
NUM_RIBS = 6
BLIND_HOLE_DIAMETER = 2
BLIND_HOLE_DEPTH = 4
CHAMFER_SIZE = 0.5

body = s3d.cylinder("body", OUTER_DIAMETER, WIDTH)
cavity = s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, INNER_DIAMETER)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(NUM_RIBS, OUTER_DIAMETER / 2 + RIB_THICKNESS / 2), z=(WIDTH - RIB_HEIGHT) / 2 + RIB_THICKNESS / 2)
s3d.join(body, ribs)
bore = s3d.cylinder("blind bore", BLIND_HOLE_DIAMETER, BLIND_HOLE_DEPTH)
bore = s3d.at(bore, x=OUTER_DIAMETER / 2 + RIB_THICKNESS - BLIND_HOLE_DEPTH / 2, z=(WIDTH - RIB_HEIGHT) / 2 + RIB_THICKNESS / 2, ry=90)
s3d.cut(body, bore)