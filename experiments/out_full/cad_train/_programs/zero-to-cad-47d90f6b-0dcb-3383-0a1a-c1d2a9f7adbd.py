import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 8.0
WALL_THICKNESS = 2.0
PIN_DIAMETER = 6.0
CLEARANCE_HOLE_DIAMETER = 4.0
CLEARANCE_HOLE_RADIUS = 30.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0

NUM_RIBS = int((LENGTH - RIB_WIDTH) // RIB_SPACING) + 1
solid = s3d.extrude("base", s3d.rect(LENGTH, WIDTH), THICKNESS)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS), THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(solid, cavity)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(NUM_RIBS, 1, RIB_SPACING), x=-RIB_SPACING / 8, z=THICKNESS)
s3d.join(solid, ribs)
s3d.hole(solid, PIN_DIAMETER, depth=THICKNESS + RIB_HEIGHT, on=(0, 0))
s3d.hole(solid, CLEARANCE_HOLE_DIAMETER, depth=THICKNESS + RIB_HEIGHT, on=s3d.ring(6, CLEARANCE_HOLE_RADIUS))
s3d.chamfer(solid, CHAMFER_DISTANCE, angle=30)