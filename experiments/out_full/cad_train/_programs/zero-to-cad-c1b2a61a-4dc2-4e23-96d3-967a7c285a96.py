import sand3d as s3d

BASE_DIAMETER = 30.0
TOP_WIDTH = 70.0
TOP_DEPTH = 40.0
HOUSING_HEIGHT = 80.0
SECTION_COUNT = 6
CHAMFER_SIZE = 2.0
SENSOR_RADIUS = 8.0
SENSOR_CLEARANCE = 1.0

bottom = s3d.rect(BASE_DIAMETER, BASE_DIAMETER)
top = s3d.at(s3d.rect(TOP_WIDTH, TOP_DEPTH), z=HOUSING_HEIGHT)
housing = s3d.loft("ThermostatHousing", bottom, top)
s3d.hole(housing, 2 * (SENSOR_RADIUS + SENSOR_CLEARANCE))
s3d.chamfer(housing, CHAMFER_SIZE, angle=45)
