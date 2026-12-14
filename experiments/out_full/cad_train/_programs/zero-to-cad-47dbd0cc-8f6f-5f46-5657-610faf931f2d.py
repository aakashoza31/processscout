import sand3d as s3d

OVERALL_DIAMETER = 70
KNOB_HEIGHT = 25
WALL_THICKNESS = 2
SENSOR_POCKET_WIDTH = 20
SENSOR_POCKET_HEIGHT = 8
SENSOR_POCKET_DEPTH = 4
SLIT_WIDTH = 4
SLIT_HEIGHT = 12
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 2.0

radius = OVERALL_DIAMETER / 2
profile = s3d.poly([(0, 0), (radius - CHAMFER_SIZE, 0), (radius, CHAMFER_SIZE), (radius, KNOB_HEIGHT - FILLET_RADIUS), s3d.arc(center=(radius - FILLET_RADIUS, KNOB_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, KNOB_HEIGHT)])
body = s3d.revolve("Knob", profile)
pocket_tool = s3d.extrude("Sensor pocket tool", s3d.rect(SENSOR_POCKET_WIDTH, SENSOR_POCKET_HEIGHT), SENSOR_POCKET_DEPTH)
pocket_tool = s3d.at(pocket_tool, z=KNOB_HEIGHT - SENSOR_POCKET_DEPTH)
s3d.cut(body, pocket_tool)
slit_radius = radius - WALL_THICKNESS - 1
slit_depth = WALL_THICKNESS + 0.5
slit_tool = s3d.extrude("Vent slit tool", s3d.rect(SLIT_WIDTH, SLIT_HEIGHT), slit_depth)
slit_tool = s3d.at(slit_tool, on=s3d.ring(3, slit_radius), z=KNOB_HEIGHT - slit_depth)
s3d.cut(body, slit_tool)