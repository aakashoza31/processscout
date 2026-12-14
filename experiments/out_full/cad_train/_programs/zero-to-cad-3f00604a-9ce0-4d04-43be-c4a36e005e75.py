import sand3d as s3d

TOTAL_LENGTH = 60.0
OUTER_RADIUS = 30.0
WALL_THICKNESS = 5.0
INLET_RADIUS = 8.0
INLET_OFFSET = 15.0
INLET_DEPTH = TOTAL_LENGTH - 10.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 3.0
RIB_COUNT = 6
LIP_THICKNESS = 2.0
LIP_HEIGHT = 2.0
SPLIT_GROOVE_WIDTH = 2.0
SPLIT_GROOVE_DEPTH = OUTER_RADIUS - WALL_THICKNESS - 1.0

groove_depth = SPLIT_GROOVE_DEPTH + WALL_THICKNESS + 2.0
body = s3d.cylinder("Body", OUTER_RADIUS * 2, TOTAL_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, TOTAL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
inlet = s3d.at(s3d.cylinder("Inlet cutter", INLET_RADIUS * 2, INLET_DEPTH + 2), x=(INLET_DEPTH + 2) / 2, y=INLET_OFFSET, z=30, ry=90)
s3d.cut(body, inlet)
groove = s3d.at(s3d.box("Split groove", SPLIT_GROOVE_WIDTH, SPLIT_GROOVE_DEPTH, groove_depth), y=TOTAL_LENGTH / 2, z=30 + OUTER_RADIUS - SPLIT_GROOVE_DEPTH / 2 - groove_depth / 2)
s3d.cut(body, groove)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), z=0)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0))
s3d.join(body, ribs)
lip = s3d.at(s3d.cylinder("Sealing lip", (INLET_RADIUS + LIP_THICKNESS) * 2, LIP_HEIGHT), x=LIP_HEIGHT / 2, y=INLET_OFFSET, z=OUTER_RADIUS + LIP_THICKNESS / 2 + 30, ry=90)
s3d.join(body, lip)
