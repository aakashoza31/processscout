import sand3d as s3d
OUTER_RADIUS = 30.0
OUTER_HEIGHT = 60.0
WALL_THICKNESS = 3.0
STEP_HEIGHT = 20.0
STEP_REDUCTION = 5.0
INLET_WIDTH = 10.0
INLET_HEIGHT = 8.0
INLET_OFFSET = 15.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
INNER_STEP_RADIUS = INNER_RADIUS - STEP_REDUCTION
channel = s3d.cylinder("channel", OUTER_RADIUS * 2, OUTER_HEIGHT)
cavity = s3d.cylinder("cavity", INNER_RADIUS * 2, OUTER_HEIGHT)
cavity = s3d.at(cavity, z=WALL_THICKNESS / 2)
s3d.cut(channel, cavity)
inlet = s3d.box("inlet", INLET_WIDTH, INLET_HEIGHT, OUTER_RADIUS * 2)
inlet = s3d.at(inlet, x=OUTER_RADIUS + 0.5, y=INLET_OFFSET, z=OUTER_HEIGHT / 2)
s3d.cut(channel, inlet)
s3d.transform(channel, x=-2.75)