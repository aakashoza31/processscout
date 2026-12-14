import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
ENCLOSURE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
RIB_SIZE = 6.0
RIB_HEIGHT = 12.0
INTERIOR_CHAMFER = 0.3
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_DEPTH = 8.0
OUTER_CHAMFER = 0.5

enclosure = s3d.extrude("Enclosure", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=INTERIOR_CHAMFER), ENCLOSURE_HEIGHT)
inner = s3d.extrude("cavity", s3d.rect(INNER_WIDTH, INNER_HEIGHT, chamfer=INTERIOR_CHAMFER), ENCLOSURE_HEIGHT)
s3d.cut(enclosure, inner)

def foot(x, y):
    return s3d.at(s3d.extrude("Foot", s3d.rect(RIB_SIZE, RIB_SIZE, chamfer=OUTER_CHAMFER), RIB_HEIGHT), x=x, y=y, z=-RIB_HEIGHT)

feet = [foot(x, y) for x in (-INNER_WIDTH / 2, INNER_WIDTH / 2) for y in (-INNER_HEIGHT / 2, INNER_HEIGHT / 2)]
s3d.join(enclosure, feet)
hole_frames = s3d.grid(2, 1, OUTER_WIDTH - 10, 0).move(y=(OUTER_HEIGHT - 10) / 2)
s3d.hole(enclosure, MOUNT_HOLE_DIAMETER, on=hole_frames, depth=MOUNT_HOLE_DEPTH)