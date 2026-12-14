import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 5.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 10.0
HOLE_DIAMETER = 6.0
HOLE_FILLET = 0.2

base = s3d.box("base", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
rib_x = s3d.at(s3d.box("rib x", PLATE_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=PLATE_THICKNESS)
rib_y = s3d.at(s3d.box("rib y", RIB_THICKNESS, PLATE_DEPTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib_x, rib_y)
s3d.hole(base, HOLE_DIAMETER)
s3d.fillet(base, HOLE_FILLET, edges="top")