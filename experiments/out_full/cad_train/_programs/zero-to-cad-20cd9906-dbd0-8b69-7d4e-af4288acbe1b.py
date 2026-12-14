import sand3d as s3d

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 2.0
TUBE_LENGTH = 80.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_COUNT = 8
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = 4.0
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_center_radius = outer_radius + RIB_HEIGHT / 2

tube = s3d.tube("Tube", OUTER_DIAMETER, 2 * inner_radius, TUBE_LENGTH)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, TUBE_LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(tube, ribs)
keyway = s3d.at(s3d.box("keyway cutter", KEYWAY_WIDTH, KEYWAY_DEPTH, TUBE_LENGTH + WALL_THICKNESS), x=outer_radius - WALL_THICKNESS / 2, z=0)
s3d.cut(tube, keyway)
s3d.chamfer(tube, CHAMFER_SIZE, edges="all", angle=1)