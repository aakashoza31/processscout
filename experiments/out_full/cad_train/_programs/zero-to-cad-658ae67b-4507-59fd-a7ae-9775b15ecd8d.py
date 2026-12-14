import sand3d as s3d
import math
BASE_SQUARE_SIDE = 2.0
TOP_OCTAGON_DIAMETER = 4.0
PART_HEIGHT = 8.0
STEPS = 4

def section(diameter, height):
    return s3d.at(s3d.polygon(8, diameter / math.cos(math.pi / 8)), z=height)

base = s3d.poly([(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)])
part = s3d.loft("lofted_part", s3d.at(base), section(TOP_OCTAGON_DIAMETER / 5, PART_HEIGHT / 5), section(2 * TOP_OCTAGON_DIAMETER / 5, 3 * PART_HEIGHT / 5), section(3 * TOP_OCTAGON_DIAMETER / 5, 6 * PART_HEIGHT / 5), section(4 * TOP_OCTAGON_DIAMETER / 5, 2 * PART_HEIGHT), section(TOP_OCTAGON_DIAMETER, 3 * PART_HEIGHT))