import sand3d as s3d
import math
OUTER_INLET_DIA = 90
OUTER_OUTLET_DIA = 70
SHROUD_HEIGHT = 30
WALL_THICKNESS = 5
CENTRAL_HOLE_DIA = 20
RIB_WIDTH = 4
RIB_HEIGHT = 12
RIB_COUNT = 12
CHAMFER_ANGLE_DEG = 3
chamfer_distance = WALL_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
outer_inlet_radius = OUTER_INLET_DIA / 2
inner_inlet_radius = outer_inlet_radius - WALL_THICKNESS
outer_outlet_radius = OUTER_OUTLET_DIA / 2
inner_outlet_radius = outer_outlet_radius - WALL_THICKNESS
shroud = s3d.revolve("Shroud", [(outer_inlet_radius - chamfer_distance, 0), (outer_inlet_radius, chamfer_distance), (outer_outlet_radius, SHROUD_HEIGHT), (inner_outlet_radius, SHROUD_HEIGHT), (inner_inlet_radius, chamfer_distance), (inner_inlet_radius + chamfer_distance, 0)])
rib_center_radius = inner_inlet_radius + RIB_WIDTH / 2
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, WALL_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(shroud, ribs)