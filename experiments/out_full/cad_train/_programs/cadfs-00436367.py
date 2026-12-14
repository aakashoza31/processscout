import sand3d as s3d

OUTER_HALF = 12.7
INNER_HALF = 10.7
BEAM_WIDTH = OUTER_HALF - INNER_HALF
OUTER_WIDTH = 2 * OUTER_HALF
DEPTH = 25.4
BEAM_CENTER = (OUTER_HALF + INNER_HALF) / 2
END_CENTER_Z = DEPTH / 2
POST_CENTER_Z = DEPTH / 2

solid = s3d.box("end rail", OUTER_WIDTH, BEAM_WIDTH, BEAM_WIDTH)
solid = s3d.at(solid, y=-BEAM_CENTER, z=0)
rail = s3d.box("end rail", OUTER_WIDTH, BEAM_WIDTH, BEAM_WIDTH)
solid = s3d.join(solid, s3d.at(rail, y=BEAM_CENTER, z=0))
rail = s3d.box("end rail", OUTER_WIDTH, BEAM_WIDTH, BEAM_WIDTH)
solid = s3d.join(solid, s3d.at(rail, x=-BEAM_CENTER, y=0, z=0, rz=90))
rail = s3d.box("end rail", OUTER_WIDTH, BEAM_WIDTH, BEAM_WIDTH)
solid = s3d.join(solid, s3d.at(rail, x=BEAM_CENTER, y=0, z=0, rz=90))

rail = s3d.box("end rail", OUTER_WIDTH, BEAM_WIDTH, BEAM_WIDTH)
solid = s3d.join(solid, s3d.at(rail, y=-BEAM_CENTER, z=DEPTH))
rail = s3d.box("end rail", OUTER_WIDTH, BEAM_WIDTH, BEAM_WIDTH)
solid = s3d.join(solid, s3d.at(rail, y=BEAM_CENTER, z=DEPTH))
rail = s3d.box("end rail", OUTER_WIDTH, BEAM_WIDTH, BEAM_WIDTH)
solid = s3d.join(solid, s3d.at(rail, x=-BEAM_CENTER, y=0, z=DEPTH, rz=90))
rail = s3d.box("end rail", OUTER_WIDTH, BEAM_WIDTH, BEAM_WIDTH)
solid = s3d.join(solid, s3d.at(rail, x=BEAM_CENTER, y=0, z=DEPTH, rz=90))

post = s3d.box("corner post", BEAM_WIDTH, BEAM_WIDTH, DEPTH)
posts = s3d.at(post, on=s3d.grid(2, 2, 2 * BEAM_CENTER, 2 * BEAM_CENTER), z=0)
solid = s3d.join(solid, posts)