import sand3d as s3d

LENGTH = 80.0
HEIGHT = 40.0
THICKNESS = 5.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 8.0
RIB_DEPTH = THICKNESS
RIB_PITCH = 12.0
NUM_RIBS = int((LENGTH - 2 * WALL_THICKNESS) // RIB_PITCH)
PLUG_HOLE_DIAMETER = 6.0
CUTOUT_DIAMETER = 4.0
NUM_CUTOUTS = 6
CHAMFER_SIZE = 0.8

plate = s3d.box("base", LENGTH, HEIGHT, THICKNESS)
rib = s3d.extrude("rib", s3d.poly([(-RIB_WIDTH / 2, 0), (RIB_WIDTH / 2, 0), (0, RIB_HEIGHT), (-RIB_WIDTH / 2, RIB_HEIGHT)]), RIB_DEPTH)
rib = s3d.at(rib, rx=90, y=HEIGHT / 2, z=THICKNESS - WALL_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(NUM_RIBS, 1, RIB_PITCH))
s3d.join(plate, ribs)
s3d.hole(plate, CUTOUT_DIAMETER, on=s3d.grid(NUM_CUTOUTS, 1, LENGTH / (NUM_CUTOUTS + 1)).move(x=-LENGTH / 2 + LENGTH / (NUM_CUTOUTS + 1)), depth=THICKNESS)
s3d.hole(plate, PLUG_HOLE_DIAMETER, on=s3d.Frame((0, 0, THICKNESS / 2), normal=(1, 0, 0)), depth=THICKNESS + 2 * WALL_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, angle=5.0)