import sand3d as s3d

WIDTH = 7341
DEPTH = 139.7
HEIGHT = 3048
BEAM_HEIGHT = 650
LEG_WIDTH = 600
LEG_HEIGHT = HEIGHT - BEAM_HEIGHT

beam = s3d.at(s3d.box("top_beam", WIDTH, DEPTH, BEAM_HEIGHT), z=LEG_HEIGHT)
left_leg = s3d.at(s3d.box("left_leg", LEG_WIDTH, DEPTH, LEG_HEIGHT), x=-WIDTH / 2 + LEG_WIDTH / 2)
center_leg = s3d.box("center_leg", LEG_WIDTH, DEPTH, LEG_HEIGHT)
right_leg = s3d.at(s3d.box("right_leg", LEG_WIDTH, DEPTH, LEG_HEIGHT), x=WIDTH / 2 - LEG_WIDTH / 2)
s3d.join(beam, left_leg, center_leg, right_leg)