import sand3d as s3d

INNER_RADIUS = 17.85
TUBE_OUTER_RADIUS = 19.05
FLANGE_OUTER_RADIUS = 25.25
FLANGE_HEIGHT = 5.11
FLANGE_INNER_STEP = 2.26
TUBE_LENGTH = 500.0

bottom_flange_top = -TUBE_LENGTH
bottom_flange_outer_step = -(TUBE_LENGTH + FLANGE_INNER_STEP)
bottom_flange_bottom = -(TUBE_LENGTH + FLANGE_HEIGHT)
profile = [(INNER_RADIUS, 0), (INNER_RADIUS, FLANGE_HEIGHT), (FLANGE_OUTER_RADIUS, FLANGE_HEIGHT), (FLANGE_OUTER_RADIUS, FLANGE_INNER_STEP), (TUBE_OUTER_RADIUS, 0), (TUBE_OUTER_RADIUS, bottom_flange_top), (FLANGE_OUTER_RADIUS, bottom_flange_outer_step), (FLANGE_OUTER_RADIUS, bottom_flange_bottom), (INNER_RADIUS, bottom_flange_bottom), (INNER_RADIUS, bottom_flange_top)]
tube = s3d.revolve("ParametricRevolvedTube", profile)
s3d.transform(tube, z=TUBE_LENGTH + FLANGE_HEIGHT)