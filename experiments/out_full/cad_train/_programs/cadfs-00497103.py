import sand3d as s3d
LENGTH = 101.6
WIDTH = 63.5
BASE_HEIGHT = 6.35
STEP_HEIGHT = 6.35
TOOTH_WIDTH = 12.7
TOOTH_DEPTH = 6.35
JOIN_OVERLAP = 0.1
REAR_EDGE = -31.75
REAR_RAIL_TOP = -25.4
REAR_CENTRAL_START = -6.223
CENTRAL_END = 14.097
FRONT_RAIL_END = 22.9235
body = s3d.box("Body", LENGTH, WIDTH, BASE_HEIGHT)
rear = s3d.at(s3d.box("RearRail", LENGTH, REAR_RAIL_TOP - REAR_EDGE, STEP_HEIGHT), y=(REAR_EDGE + REAR_RAIL_TOP) / 2, z=BASE_HEIGHT - JOIN_OVERLAP)
central = s3d.at(s3d.box("CentralPlatform", LENGTH, CENTRAL_END - REAR_CENTRAL_START, STEP_HEIGHT), y=(REAR_CENTRAL_START + CENTRAL_END) / 2, z=BASE_HEIGHT - JOIN_OVERLAP)
front = s3d.at(s3d.box("FrontRail", LENGTH, FRONT_RAIL_END - CENTRAL_END, STEP_HEIGHT), y=(CENTRAL_END + FRONT_RAIL_END) / 2, z=BASE_HEIGHT - JOIN_OVERLAP)
s3d.join(body, rear, central, front)
side_teeth = []
for side in (-1, 1):
    for x_start in (-LENGTH / 2, -LENGTH / 2 + 2 * TOOTH_WIDTH, -LENGTH / 2 + 4 * TOOTH_WIDTH, -LENGTH / 2 + 6 * TOOTH_WIDTH):
        side_teeth.append(s3d.at(s3d.box("SideTooth", TOOTH_WIDTH, TOOTH_DEPTH, BASE_HEIGHT), x=x_start + TOOTH_WIDTH / 2, y=side * (WIDTH / 2 + TOOTH_DEPTH / 2 - JOIN_OVERLAP), z=BASE_HEIGHT))
end_teeth = []
for side in (-1, 1):
    for y in (-WIDTH / 2 + TOOTH_DEPTH / 2, WIDTH / 2 - TOOTH_DEPTH / 2):
        end_teeth.append(s3d.at(s3d.box("EndTooth", TOOTH_DEPTH, TOOTH_DEPTH, BASE_HEIGHT), x=side * (LENGTH / 2 + TOOTH_DEPTH / 2 - JOIN_OVERLAP), y=y, z=BASE_HEIGHT))
s3d.join(body, side_teeth, end_teeth)