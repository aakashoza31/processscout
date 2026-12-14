import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
PILOT_HOLE_DIAMETER = 12.0
RIM_WIDTH = 5.0
RIM_HEIGHT = 3.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 1.5
GROOVE_RADIUS_OFFSET = 2.0
EDGE_CHAMFER = 0.5
RIB_WIDTH = 4.0
RIB_LENGTH = 30.0
RIB_THICKNESS = 2.0

groove_radius = OUTER_DIAMETER / 2 + RIM_WIDTH - GROOVE_RADIUS_OFFSET
rib_radius = OUTER_DIAMETER / 2 - RIM_WIDTH - RIB_WIDTH / 2

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS - RIM_HEIGHT)
rim = s3d.at(s3d.cylinder("rim", OUTER_DIAMETER + 2 * RIM_WIDTH, RIM_HEIGHT), z=PLATE_THICKNESS - RIM_HEIGHT)
s3d.join(plate, rim)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
s3d.hole(plate, PILOT_HOLE_DIAMETER)
groove = s3d.at(s3d.cylinder("groove cutter", groove_radius * 2, GROOVE_WIDTH), z=PLATE_THICKNESS - GROOVE_DEPTH - GROOVE_WIDTH)
s3d.cut(plate, groove)
ribs = [s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), y=position, z=PLATE_THICKNESS - RIB_THICKNESS) for position in (rib_radius, -rib_radius)]
s3d.join(plate, ribs)