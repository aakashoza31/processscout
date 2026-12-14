import sand3d as s3d

TOTAL_WIDTH = 80.0
TOTAL_HEIGHT = 60.0
PLATE_THICKNESS = 6.0
MARGIN = 10.0
GRID_SPACING = 20.0
GRID_HOLE_DIA = 5.0
CENTER_HOLE_DIA = 12.0
CENTER_HOLE_DEPTH = 4.0
EDGE_FILLET = 3.0
EDGE_CHAMFER = 1.5
RIB_BASE = 30.0
RIB_HEIGHT = 20.0
RIB_THICK = 4.0

plate = s3d.extrude("Plate", s3d.rect(TOTAL_WIDTH, TOTAL_HEIGHT, r=EDGE_FILLET), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, angle=45)
s3d.hole(plate, GRID_HOLE_DIA, on=s3d.grid(4, 3, GRID_SPACING, GRID_SPACING))
s3d.hole(plate, CENTER_HOLE_DIA, depth=CENTER_HOLE_DEPTH, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
rib_profile = s3d.poly([(-(TOTAL_WIDTH / 2 + RIB_THICK / 2), 0), (-(TOTAL_WIDTH / 2 + RIB_THICK / 2) + RIB_BASE, RIB_HEIGHT / 2), (-(TOTAL_WIDTH / 2 + RIB_THICK / 2) + RIB_BASE, -RIB_HEIGHT / 2)])
rib = s3d.extrude("Triangular Rib", rib_profile, RIB_THICK)
rib = s3d.at(rib, z=PLATE_THICKNESS / 2)
s3d.chamfer(rib, EDGE_CHAMFER)
s3d.join(plate, rib)