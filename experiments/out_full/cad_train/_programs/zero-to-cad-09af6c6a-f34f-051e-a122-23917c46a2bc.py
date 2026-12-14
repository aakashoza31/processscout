import sand3d as s3d

RAIL_LENGTH = 80.0
OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
OIL_GROOVE_WIDTH = 4.0
OIL_GROOVE_DEPTH = 2.0
SENSOR_HOLE_DIAMETER = 5.0
SENSOR_HOLE_DEPTH = 8.0

rail = s3d.revolve("Rail", [(INNER_RADIUS, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, RAIL_LENGTH * 0.6), (INNER_RADIUS * 1.2, RAIL_LENGTH), (INNER_RADIUS, RAIL_LENGTH)])
groove = s3d.box("OilGrooveCutter", OIL_GROOVE_WIDTH, RAIL_LENGTH, OIL_GROOVE_DEPTH)
groove = s3d.at(groove, x=OUTER_RADIUS - OIL_GROOVE_DEPTH / 2, z=RAIL_LENGTH / 2 - OIL_GROOVE_DEPTH / 2)
s3d.cut(rail, groove)
sensor = s3d.cylinder("SensorHoleCutter", SENSOR_HOLE_DIAMETER, SENSOR_HOLE_DEPTH)
sensor = s3d.at(sensor, x=OUTER_RADIUS - SENSOR_HOLE_DEPTH / 2, z=RAIL_LENGTH / 2, ry=90)
s3d.cut(rail, s3d.at(sensor, on=s3d.ring(3, 0, start=0)))