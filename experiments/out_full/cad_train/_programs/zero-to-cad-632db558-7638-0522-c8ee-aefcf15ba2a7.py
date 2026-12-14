import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 2.0
HEAT_SINK_THICKNESS = 3.0
HEAT_SINK_AREA_LENGTH = 60.0
HEAT_SINK_AREA_WIDTH = 40.0
HEAT_SINK_HOLE_DIAMETER = 3.0
HEAT_SINK_HOLE_PITCH = 8.0
SENSOR_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 2.0
RIB_SPACING = 10.0

housing = s3d.box("housing", OUTER_LENGTH, OUTER_WIDTH, HOUSING_HEIGHT)
cavity = s3d.box("cavity", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, HOUSING_HEIGHT - WALL_THICKNESS)
housing = s3d.cut(housing, cavity)
plate_z = WALL_THICKNESS
plate = s3d.at(s3d.box("heat sink plate", HEAT_SINK_AREA_LENGTH, HEAT_SINK_AREA_WIDTH, HEAT_SINK_THICKNESS), z=plate_z)
s3d.hole(plate, HEAT_SINK_HOLE_DIAMETER, on=s3d.grid(7, 5, HEAT_SINK_HOLE_PITCH, HEAT_SINK_HOLE_PITCH))
tab_width = (OUTER_WIDTH - HEAT_SINK_AREA_WIDTH) / 2
tab = s3d.at(s3d.box("attachment tab", HEAT_SINK_AREA_LENGTH - 2 * WALL_THICKNESS, tab_width, HEAT_SINK_THICKNESS), y=HEAT_SINK_AREA_WIDTH / 2 + tab_width / 2, z=plate_z)
s3d.join(plate, tab)
s3d.join(housing, plate)
s3d.hole(housing, SENSOR_HOLE_DIAMETER, on=s3d.Frame((OUTER_LENGTH / 2, 0, HOUSING_HEIGHT / 2), normal=(1, 0, 0)))
ribs = s3d.at(s3d.box("rib", HEAT_SINK_AREA_LENGTH - 2 * WALL_THICKNESS, RIB_WIDTH, WALL_THICKNESS), on=s3d.grid(1, 3, 0, RIB_SPACING).move(y=RIB_SPACING), z=plate_z + HEAT_SINK_THICKNESS / 2 + WALL_THICKNESS / 2)
s3d.join(housing, ribs)
s3d.chamfer(housing, CHAMFER_SIZE, angle=60)