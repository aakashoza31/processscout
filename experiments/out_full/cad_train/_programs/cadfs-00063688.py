import sand3d as s3d

HEIGHT = 120.0
OUTER_RADIUS = 85.0
STEP_COUNT = 7
STEP_HEIGHT = HEIGHT / STEP_COUNT
STEP_RADIUS = OUTER_RADIUS / STEP_COUNT

OVERLAP = STEP_HEIGHT * 0.001

def tier(index):
    radius = OUTER_RADIUS - index * STEP_RADIUS
    if index == 0:
        return s3d.cylinder("tier", 2 * radius, STEP_HEIGHT)
    return s3d.at(s3d.cylinder("tier", 2 * radius, STEP_HEIGHT + OVERLAP / 2), z=index * STEP_HEIGHT - OVERLAP / 2)

base = tier(0)
s3d.join(base, [tier(index) for index in range(1, STEP_COUNT)])