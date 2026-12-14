import sand3d as s3d

OVERALL_WIDTH = 500
OVERALL_DEPTH = 500
QUADRANT_SIZE = OVERALL_WIDTH / 2
WALL = 25
BASE_THICKNESS = WALL

plate = s3d.box("bottom", OVERALL_WIDTH, OVERALL_DEPTH, BASE_THICKNESS)

# Each tower is a hollow square section rising from the common floor.
def tower(height, x, y):
    outer = s3d.at(s3d.box("tower", QUADRANT_SIZE, QUADRANT_SIZE, height - BASE_THICKNESS), x=x, y=y, z=BASE_THICKNESS)
    inner = s3d.at(s3d.box("opening", QUADRANT_SIZE - 2 * WALL, QUADRANT_SIZE - 2 * WALL, height), x=x, y=y, z=BASE_THICKNESS)
    s3d.cut(outer, inner)
    return outer

# Heights progress around the four quadrants.
heights = [625, 525, 425, 325]
origins = [(-125, 125), (125, 125), (125, -125), (-125, -125)]
towers = [tower(h, x, y) for h, (x, y) in zip(heights, origins)]
s3d.join(plate, towers)