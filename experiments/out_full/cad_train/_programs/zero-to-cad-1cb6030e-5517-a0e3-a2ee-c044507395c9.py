import sand3d as s3d

OVERALL_DIAMETER = 80.0
BASE_THICKNESS = 8.0
SEAT_HEIGHT = 12.0
NUM_LOFT_STEPS = 6
SMALL_RADIUS = 5.0
STEP_DECREMENT = (OVERALL_DIAMETER / 2 - SMALL_RADIUS) / (NUM_LOFT_STEPS - 1)
TWIST_PER_STEP = 5.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_HOLE_RADIUS = OVERALL_DIAMETER / 2 - 10.0

base = s3d.cylinder("ValveSeat", OVERALL_DIAMETER, BASE_THICKNESS)
seat = s3d.loft("Seat loft",
    s3d.at(s3d.circle(OVERALL_DIAMETER), on=s3d.Frame((0, 0, BASE_THICKNESS))),
    s3d.at(s3d.circle(OVERALL_DIAMETER - 2 * STEP_DECREMENT), on=s3d.Frame((0, 0, 26.4)).turn(rz=TWIST_PER_STEP)),
    s3d.at(s3d.circle(OVERALL_DIAMETER - 4 * STEP_DECREMENT), on=s3d.Frame((0, 0, 39.2)).turn(rz=2 * TWIST_PER_STEP)),
    s3d.at(s3d.circle(OVERALL_DIAMETER - 6 * STEP_DECREMENT), on=s3d.Frame((0, 0, 54.4)).turn(rz=3 * TWIST_PER_STEP)),
    s3d.at(s3d.circle(OVERALL_DIAMETER - 8 * STEP_DECREMENT), on=s3d.Frame((0, 0, 72.0)).turn(rz=4 * TWIST_PER_STEP)),
    s3d.at(s3d.circle(2 * SMALL_RADIUS), on=s3d.Frame((0, 0, 92.0)).turn(rz=5 * TWIST_PER_STEP)))
s3d.join(base, seat)
s3d.hole(base, BOLT_HOLE_DIAMETER, on=s3d.ring(4, BOLT_HOLE_RADIUS))