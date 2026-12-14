import sand3d as s3d

PROFILE_WIDTH = 20.0
PROFILE_HEIGHT = 20.0
LENGTH = 400.0
BORE_RADIUS = 2.72
SLOT_NECK_WIDTH = 2.16
SLOT_NECK_DEPTH = 1.60
SLOT_CAVITY_WIDTH = 4.80
SLOT_CAVITY_DEPTH = 2.40
BOOLEAN_EPSILON = 0.02
BEVEL_RADIUS = 0.18

outer = s3d.box("Aluminium extrusion", PROFILE_WIDTH, PROFILE_HEIGHT, LENGTH)
s3d.hole(outer, 2 * BORE_RADIUS)

slot_depth = SLOT_NECK_DEPTH + SLOT_CAVITY_DEPTH
neck_overhang = 2 * BOOLEAN_EPSILON
neck_y = PROFILE_HEIGHT / 2 - SLOT_NECK_DEPTH / 2
cavity_y = PROFILE_HEIGHT / 2 - SLOT_NECK_DEPTH - SLOT_CAVITY_DEPTH / 2
neck_x = PROFILE_WIDTH / 2 - SLOT_NECK_DEPTH / 2
cavity_x = PROFILE_WIDTH / 2 - SLOT_NECK_DEPTH - SLOT_CAVITY_DEPTH / 2

neck = s3d.box("top slot neck", SLOT_NECK_WIDTH, SLOT_NECK_DEPTH + neck_overhang, LENGTH + 2 * BOOLEAN_EPSILON)
cavity = s3d.box("top slot cavity", SLOT_CAVITY_WIDTH, SLOT_CAVITY_DEPTH, LENGTH + 2 * BOOLEAN_EPSILON)
s3d.cut(outer, s3d.at(neck, y=neck_y), s3d.at(cavity, y=cavity_y))

neck = s3d.box("bottom slot neck", SLOT_NECK_WIDTH, SLOT_NECK_DEPTH + neck_overhang, LENGTH + 2 * BOOLEAN_EPSILON)
cavity = s3d.box("bottom slot cavity", SLOT_CAVITY_WIDTH, SLOT_CAVITY_DEPTH, LENGTH + 2 * BOOLEAN_EPSILON)
s3d.cut(outer, s3d.at(neck, y=-neck_y), s3d.at(cavity, y=-cavity_y))

neck = s3d.box("right slot neck", SLOT_NECK_DEPTH + neck_overhang, SLOT_NECK_WIDTH, LENGTH + 2 * BOOLEAN_EPSILON)
cavity = s3d.box("right slot cavity", SLOT_CAVITY_DEPTH, SLOT_CAVITY_WIDTH, LENGTH + 2 * BOOLEAN_EPSILON)
s3d.cut(outer, s3d.at(neck, x=neck_x), s3d.at(cavity, x=cavity_x))

neck = s3d.box("left slot neck", SLOT_NECK_DEPTH + neck_overhang, SLOT_NECK_WIDTH, LENGTH + 2 * BOOLEAN_EPSILON)
cavity = s3d.box("left slot cavity", SLOT_CAVITY_DEPTH, SLOT_CAVITY_WIDTH, LENGTH + 2 * BOOLEAN_EPSILON)
s3d.cut(outer, s3d.at(neck, x=-neck_x), s3d.at(cavity, x=-cavity_x))

s3d.soften(outer, BEVEL_RADIUS, angle=25)