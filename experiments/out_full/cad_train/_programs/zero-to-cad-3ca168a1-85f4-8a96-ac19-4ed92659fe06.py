import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 100.0
WALL_THICKNESS = 6.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 4.0
RIB_COUNT = 12
INLET_DIAMETER = 12.0
OUTLET_DIAMETER = 12.0
INLET_OFFSET = 20.0
OUTLET_OFFSET = LENGTH - 20.0
CHAMFER_DIST = 1.0

outer = s3d.cylinder("sleeve", OUTER_DIAMETER, LENGTH)
inner_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS
inner = s3d.cylinder("core", inner_radius * 2, LENGTH)
s3d.cut(outer, inner)

rib_center_radius = inner_radius + RIB_HEIGHT / 2
rib = s3d.box("rib", RIB_HEIGHT, RIB_THICKNESS, LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(outer, ribs)

port_depth = WALL_THICKNESS + 2
port_center_x = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2 + port_depth / 2
inlet_frame = s3d.Frame((port_center_x, 0, INLET_OFFSET), normal=(1, 0, 0))
outlet_frame = s3d.Frame((port_center_x, 0, OUTLET_OFFSET), normal=(1, 0, 0))
s3d.hole(outer, INLET_DIAMETER, on=inlet_frame, depth=port_depth)
s3d.hole(outer, OUTLET_DIAMETER, on=outlet_frame, depth=port_depth)
s3d.chamfer(outer, CHAMFER_DIST, angle=30)