import sand3d as s3d
import math

HOUSING_LENGTH = 80.0
INLET_RADIUS = 30.0
OUTLET_RADIUS = 45.0
WALL_THICKNESS = 5.0
FIN_THICKNESS = 2.0
FIN_COUNT = 12

inner_inlet = INLET_RADIUS - WALL_THICKNESS
inner_outlet = OUTLET_RADIUS - WALL_THICKNESS
avg_inner = (INLET_RADIUS + inner_inlet) / 2.0
avg_outer = (OUTLET_RADIUS + inner_outlet) / 2.0
fin_radial_length = avg_outer - avg_inner

housing = s3d.revolve("housing", [(inner_inlet, 0), (INLET_RADIUS, 0), (OUTLET_RADIUS, HOUSING_LENGTH), (inner_outlet, HOUSING_LENGTH)])
fin = s3d.extrude("fin", s3d.rect(fin_radial_length, FIN_THICKNESS), HOUSING_LENGTH)
fin = s3d.at(fin, x=avg_inner + fin_radial_length / 2)
fins = s3d.at(fin, on=s3d.ring(FIN_COUNT, 0))
housing = s3d.join(housing, fins)