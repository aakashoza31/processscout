import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
LENGTH = 60.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 3.0
RIB_HEIGHT = 6.0
RIB_COUNT = 4
RELIEF_DEPTH = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
housing = s3d.at(s3d.revolve("Housing", [(inner_radius, 0), (outer_radius, 0), (outer_radius, LENGTH - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, LENGTH), (inner_radius + CHAMFER_SIZE, LENGTH), (inner_radius, LENGTH - CHAMFER_SIZE)]), z=LENGTH / 2)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, LENGTH), on=s3d.ring(RIB_COUNT, outer_radius - RIB_THICKNESS / 2), z=LENGTH)
s3d.join(housing, ribs)
relief = s3d.at(s3d.box("ReliefCutter", RELIEF_DEPTH, RIB_HEIGHT, LENGTH), x=outer_radius - RELIEF_DEPTH / 2, z=LENGTH)
s3d.cut(housing, relief)