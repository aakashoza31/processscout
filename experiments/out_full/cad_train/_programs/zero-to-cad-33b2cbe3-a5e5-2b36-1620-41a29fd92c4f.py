import sand3d as s3d

SHAFT_LENGTH = 40.0
SHAFT_RADIUS = 15.0
TOOTH_HEIGHT = 5.0
TOOTH_WIDTH = 3.0
TOOTH_COUNT = 20
FLANGE_LENGTH = 50.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 5.0
FLANGE_OVERLAP = 1.0
HOLE_DIAMETER = 3.0
HOLE_CIRCLE_RADIUS = 12.0
HOLE_PATTERN_COUNT = 24
CHAMFER_SIZE = 0.5

shaft = s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH)
teeth = s3d.at(
    s3d.box("tooth", TOOTH_WIDTH, TOOTH_HEIGHT, SHAFT_LENGTH),
    on=s3d.ring(TOOTH_COUNT, SHAFT_RADIUS - TOOTH_HEIGHT / 2)
)
s3d.join(shaft, teeth)
flange = s3d.at(
    s3d.box("flange", FLANGE_LENGTH, FLANGE_WIDTH, FLANGE_THICKNESS),
    x=SHAFT_RADIUS - FLANGE_OVERLAP + FLANGE_LENGTH / 2,
    z=SHAFT_LENGTH
)
s3d.join(shaft, flange)
s3d.chamfer(shaft, CHAMFER_SIZE, edges="all", angle=30)
s3d.hole(shaft, HOLE_DIAMETER, depth=SHAFT_LENGTH + FLANGE_THICKNESS + 2)
s3d.hole(
    shaft,
    HOLE_DIAMETER,
    depth=FLANGE_LENGTH + 2,
    on=s3d.ring(
        HOLE_PATTERN_COUNT,
        HOLE_CIRCLE_RADIUS,
        on=s3d.Frame(
            (SHAFT_RADIUS - FLANGE_OVERLAP + FLANGE_LENGTH / 2, 0, SHAFT_LENGTH + FLANGE_THICKNESS / 2),
            normal=(1, 0, 0),
            up=(0, 0, 1)
        )
    )
)