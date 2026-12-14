import sand3d as s3d

TOTAL_LENGTH = 80.0
OUTER_RADIUS = 30.0
WALL_THICKNESS = 4.0
INLET_RADIUS = OUTER_RADIUS - WALL_THICKNESS - 6.0
OUTLET_RADIUS = OUTER_RADIUS - WALL_THICKNESS - 2.0
RIB_DIAMETER = 3.0
RIB_COUNT = 6
COUNTERBORE_DIA = 10.0
COUNTERBORE_DEPTH = 8.0
CHAMFER_SIZE = 1.5

body = s3d.cylinder("body", 2 * OUTER_RADIUS, TOTAL_LENGTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom", angle=30)
cavity = s3d.at(s3d.cone("cavity", 2 * INLET_RADIUS, TOTAL_LENGTH / 2 + 1, d2=2 * (INLET_RADIUS + (OUTLET_RADIUS - INLET_RADIUS) / 2)), z=TOTAL_LENGTH / 2)
s3d.cut(body, cavity)

def rib_at(x, y):
    rib = s3d.box("rib", RIB_DIAMETER, TOTAL_LENGTH, RIB_DIAMETER)
    return s3d.at(rib, x=x, y=y, z=TOTAL_LENGTH / 2 + RIB_DIAMETER / 2)

# Six parallel source ribs are placed on the circle at inlet radius plus half their width; coordinates are rounded to 0.01 mm.
RIB_CENTRES = [(21.5, 0), (10.75, 18.62), (-10.75, 18.62), (-21.5, 0), (-10.75, -18.62), (10.75, -18.62)]
ribs = [rib_at(x, y) for x, y in RIB_CENTRES]
s3d.join(body, ribs)