import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 80.0
FLANGE_THICKNESS = 10.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 4.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = FLANGE_THICKNESS - 2.0
HOLE_EDGE_MARGIN = 12.0
CHAMFER_SIZE = 2.0
RIB_OVERLAP = 0.01

plate = s3d.box("Flange", FLANGE_WIDTH, FLANGE_HEIGHT, FLANGE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE)

rib_count = int((FLANGE_WIDTH - RIB_SPACING) // RIB_SPACING)
forbidden = None
rib_x = [-FLANGE_WIDTH / 2 + RIB_SPACING / 2 + i * RIB_SPACING for i in range(rib_count)]
rib_y = [-FLANGE_HEIGHT / 2 + RIB_SPACING / 2 + i * RIB_SPACING for i in range(rib_count)]
ribs = []
for x in rib_x:
    ribs.append(s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, FLANGE_THICKNESS), x=x, y=FLANGE_HEIGHT / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP))
    ribs.append(s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, FLANGE_THICKNESS), x=x, y=-FLANGE_HEIGHT / 2 - RIB_HEIGHT / 2 + RIB_OVERLAP))
for y in rib_y:
    ribs.append(s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, FLANGE_THICKNESS), x=-FLANGE_WIDTH / 2 - RIB_HEIGHT / 2 + RIB_OVERLAP, y=y))
    ribs.append(s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, FLANGE_THICKNESS), x=FLANGE_WIDTH / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP, y=y))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(0, 0), (HOLE_EDGE_MARGIN, HOLE_EDGE_MARGIN), (-HOLE_EDGE_MARGIN, HOLE_EDGE_MARGIN), (HOLE_EDGE_MARGIN, -HOLE_EDGE_MARGIN), (-HOLE_EDGE_MARGIN, -HOLE_EDGE_MARGIN)])