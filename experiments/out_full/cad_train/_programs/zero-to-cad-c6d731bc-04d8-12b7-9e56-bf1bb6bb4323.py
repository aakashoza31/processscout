import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 5.0
LIP_OFFSET = 6.0
EDGE_MARGIN = 2.0
EDGE_HEIGHT = 3.0
CHAMFER = 0.5
BLIND_HOLE_DIA = 4.0
BLIND_HOLE_DEPTH = 4.0
RIB_WIDTH = 4.0
RIB_SPACING = 20.0

part = s3d.extrude("Bracket", s3d.poly([(-LENGTH / 2, -WIDTH / 2), (LENGTH / 2, -WIDTH / 2), (LENGTH / 2, WIDTH / 2), (-LENGTH / 2 + LIP_OFFSET, WIDTH / 2), (-LENGTH / 2 + LIP_OFFSET, -WIDTH / 2 + LIP_OFFSET), (-LENGTH / 2, -WIDTH / 2 + LIP_OFFSET)]), THICKNESS)
lip = s3d.at(s3d.box("Lip", LENGTH + 2 * EDGE_MARGIN, WIDTH + 2 * EDGE_MARGIN, EDGE_HEIGHT), z=THICKNESS - 0.1)
s3d.join(part, lip)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, WIDTH - 2 * THICKNESS, THICKNESS), on=s3d.grid(3, 1, RIB_SPACING), z=0)
s3d.join(part, ribs)
s3d.chamfer(part, CHAMFER, edges="side", angle=1)
s3d.hole(part, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=(20.0 - LENGTH / 2, 10.0 - WIDTH / 2))