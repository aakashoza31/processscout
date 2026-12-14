import sand3d as s3d

WIDTH = 60
LENGTH = 80
HEIGHT = 100
FLANGE_T = 8
WEB_T = 6

beam = s3d.box("front_flange", WIDTH, FLANGE_T, HEIGHT)
beam = s3d.at(beam, y=-LENGTH / 2 + FLANGE_T / 2)
back_flange = s3d.at(s3d.box("back_flange", WIDTH, FLANGE_T, HEIGHT), y=LENGTH / 2 - FLANGE_T / 2)
web = s3d.box("web", WEB_T, LENGTH - 2 * FLANGE_T, HEIGHT)
s3d.join(beam, back_flange, web)
