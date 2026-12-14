import sand3d as s3d

INNER_DIAMETER = 35.6
OUTER_DIAMETER = 80.0
THICKNESS = 12.0
STEP_WIDTH = 5.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_COUNT = 4
HOLE_DIAMETER = 5.0
HOLE_COUNT = 5
CHAMFER_DISTANCE = 0.8
HOLE_START_ANGLE = 15.0

inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
step_height = THICKNESS / 2
hole_radius = outer_radius - HOLE_DIAMETER / 2 - 2.0
base = s3d.revolve("Base", [
    (inner_radius, 0),
    (outer_radius, 0),
    (outer_radius, THICKNESS),
    (inner_radius + STEP_WIDTH, THICKNESS),
    (inner_radius + STEP_WIDTH, step_height),
    (inner_radius, step_height),
])
s3d.chamfer(base, CHAMFER_DISTANCE)
ribs = s3d.at(
    s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT),
    x=outer_radius - RIB_WIDTH / 2,
    z=THICKNESS,
    on=s3d.ring(RIB_COUNT, 0),
)
s3d.join(base, ribs)
s3d.hole(
    base,
    HOLE_DIAMETER,
    depth=THICKNESS + RIB_HEIGHT + 2.0,
    on=s3d.ring(HOLE_COUNT, hole_radius, start=HOLE_START_ANGLE),
)