import sand3d as s3d

OUTER_RADIUS = 95.25
PLATE_HALF_SIZE = 97.79
BASE_DEPTH = 2.54
FIRST_RISE = 5.08
SECOND_RISE = 7.62
HIGHEST_RISE = 10.16
INNER_RADIUS = 12.3952
SMALL_RADIUS = 1.19
BUTTON_RADIUS_A = 2.1717
BUTTON_RADIUS_B = 2.8194
BUTTON_Y_A = -14.5669
BUTTON_Y_B = -15.2146

plate = s3d.box("single_closed_plate", 2 * PLATE_HALF_SIZE, 2 * PLATE_HALF_SIZE, BASE_DEPTH)
disk = s3d.at(s3d.cylinder("circular_rise", 2 * OUTER_RADIUS, FIRST_RISE), z=BASE_DEPTH)
inner = s3d.at(s3d.cylinder("inner_land", 2 * INNER_RADIUS, SECOND_RISE - FIRST_RISE), z=BASE_DEPTH + FIRST_RISE)
web = s3d.extrude("radial_web", s3d.rect(OUTER_RADIUS - INNER_RADIUS, 2 * SMALL_RADIUS), HIGHEST_RISE - FIRST_RISE)
webs = s3d.at(web, on=s3d.ring(6, (OUTER_RADIUS + INNER_RADIUS) / 2).move(z=BASE_DEPTH + FIRST_RISE))
button_a = s3d.at(s3d.cylinder("lower_round_feature", 2 * BUTTON_RADIUS_A, SECOND_RISE - FIRST_RISE), y=BUTTON_Y_A, z=BASE_DEPTH + FIRST_RISE)
button_b = s3d.at(s3d.cylinder("lower_round_feature_step", 2 * BUTTON_RADIUS_B, HIGHEST_RISE - SECOND_RISE), y=BUTTON_Y_B, z=BASE_DEPTH + SECOND_RISE)
center = s3d.at(s3d.extrude("central_land", s3d.rect(2 * SMALL_RADIUS, OUTER_RADIUS), SECOND_RISE - FIRST_RISE), z=BASE_DEPTH + FIRST_RISE)
s3d.join(plate, disk, inner, webs, button_a, button_b, center)