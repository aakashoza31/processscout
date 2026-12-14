import sand3d as s3d

LOWER_RADIUS = 40.0
LOWER_HEIGHT = 90.0
NECK_RADIUS = 27.0
NECK_HEIGHT = 40.0
WALL_THICKNESS = 5.0
BORE_RADIUS = 22.0
FLANGE_OUTER_RADIUS = 35.0
FLANGE_INNER_RADIUS = 27.0
FLANGE_THICKNESS = 2.0
SHOULDER_FILLET = 13.0
FLANGE_SLOT_RADIAL = 4.0
FLANGE_SLOT_TANGENTIAL = 15.0
NECK_SLOT_DEPTH = 41.9
NECK_SLOT_WIDTH = 4.0
NECK_SLOT_LENGTH = 15.0
HOLE_RADIUS = 3.0
HOLE_DEPTH = 25.0
HOLE_BOSS_DEPTH = 1.7

body = s3d.cylinder("body", LOWER_RADIUS * 2, LOWER_HEIGHT)
s3d.fillet(body, SHOULDER_FILLET, edges="top")
s3d.join(body, s3d.at(s3d.cylinder("neck", NECK_RADIUS * 2, NECK_HEIGHT), z=LOWER_HEIGHT))
s3d.join(body, s3d.at(s3d.cylinder("flange", FLANGE_OUTER_RADIUS * 2, FLANGE_THICKNESS), z=LOWER_HEIGHT + NECK_HEIGHT))
cavity_bottom = LOWER_HEIGHT - NECK_HEIGHT
s3d.cut(body, s3d.at(s3d.cylinder("cavity", BORE_RADIUS * 2, LOWER_HEIGHT + NECK_HEIGHT + FLANGE_THICKNESS - cavity_bottom + 2.0), z=cavity_bottom))
s3d.cut(body, s3d.at(s3d.cylinder("flange opening", FLANGE_INNER_RADIUS * 2, FLANGE_THICKNESS + 2.0), z=LOWER_HEIGHT + NECK_HEIGHT - 1.0))
slot_radius = (FLANGE_INNER_RADIUS + FLANGE_OUTER_RADIUS) / 2.0
slots = s3d.at(s3d.box("radial slot", FLANGE_SLOT_RADIAL, FLANGE_SLOT_TANGENTIAL, NECK_SLOT_DEPTH), on=s3d.ring(4, slot_radius), z=LOWER_HEIGHT + NECK_HEIGHT - NECK_SLOT_DEPTH + 0.1)
s3d.cut(body, slots)
hole_radius_from_axis = NECK_RADIUS - WALL_THICKNESS / 2.0
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.ring(4, hole_radius_from_axis).move(z=LOWER_HEIGHT + NECK_HEIGHT / 2.0).turn(ry=90))
boss = s3d.at(s3d.cylinder("inner boss", HOLE_RADIUS * 2, HOLE_BOSS_DEPTH), y=BORE_RADIUS - HOLE_BOSS_DEPTH / 2.0, z=LOWER_HEIGHT + NECK_HEIGHT / 2.0, rx=90)
s3d.join(body, boss)