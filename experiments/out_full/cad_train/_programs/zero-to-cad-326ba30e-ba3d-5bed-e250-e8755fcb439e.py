import sand3d as s3d

CALIPER_LENGTH = 90.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 30.0
SECTIONS = 6
SCALE_FACTOR = 0.8
WALL_THICKNESS = 3.0
RIB_THICKNESS = 2.0
BOLT_DIAMETER = 4.0
BOLT_RADIUS = BASE_WIDTH / 2 - WALL_THICKNESS - 2.0
CHAMFER_DISTANCE = 1.0
STEP_Z = CALIPER_LENGTH / (SECTIONS - 1)
INNER_BASE_WIDTH = BASE_WIDTH - 2 * WALL_THICKNESS
INNER_BASE_HEIGHT = BASE_HEIGHT - 2 * WALL_THICKNESS
RIB_LENGTH = BASE_WIDTH - 4 * WALL_THICKNESS


def tapered_shell(name, width, height):
    return s3d.loft(name,
        s3d.at(s3d.rect(width, height), z=0),
        s3d.at(s3d.rect(width * SCALE_FACTOR, height * SCALE_FACTOR), z=STEP_Z),
        s3d.at(s3d.rect(width * SCALE_FACTOR ** 2, height * SCALE_FACTOR ** 2), z=2 * STEP_Z),
        s3d.at(s3d.rect(width * SCALE_FACTOR ** 3, height * SCALE_FACTOR ** 3), z=3 * STEP_Z),
        s3d.at(s3d.rect(width * SCALE_FACTOR ** 4, height * SCALE_FACTOR ** 4), z=4 * STEP_Z),
        s3d.at(s3d.rect(width * SCALE_FACTOR ** 5, height * SCALE_FACTOR ** 5), z=5 * STEP_Z))

housing = tapered_shell("Housing", BASE_WIDTH, BASE_HEIGHT)
inner = tapered_shell("Cavity", INNER_BASE_WIDTH, INNER_BASE_HEIGHT)
s3d.cut(housing, inner)
rib = s3d.box("InteriorRib", RIB_LENGTH, RIB_THICKNESS, CALIPER_LENGTH)
s3d.join(housing, rib, s3d.transform(s3d.copy(rib), rz=90))
s3d.hole(housing, BOLT_DIAMETER, on=s3d.ring(4, BOLT_RADIUS))
s3d.chamfer(housing, CHAMFER_DISTANCE, edges="all", angle=1.0)