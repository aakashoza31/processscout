import sand3d as s3d
WIDTH = 80.0
DEPTH = 50.0
THICKNESS = 5.0
OUTER_FILLET = 4.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0
RIB_EDGE_CLEARANCE = 5.0
HOLE_DIA = 5.0
HOLE_EDGE_CLEARANCE = 7.0
NUM_RIBS = 8
HOLE_SPACING = 13.2

plate = s3d.at(s3d.extrude("Plate", s3d.rect(WIDTH, DEPTH, r=OUTER_FILLET), THICKNESS), z=RIB_HEIGHT)
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, DEPTH - 2 * RIB_EDGE_CLEARANCE, RIB_HEIGHT), on=s3d.grid(NUM_RIBS, 1, RIB_SPACING))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(6, 1, HOLE_SPACING))
s3d.chamfer(plate, 0.5, angle=30, edges="side")