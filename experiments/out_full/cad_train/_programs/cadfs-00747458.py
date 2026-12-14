import sand3d as s3d

SIDE_LENGTH = 40
PEG_RADIUS = 5
PEG_LENGTH = 9.9

body = s3d.box("Body", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH)
peg = s3d.cylinder("peg", PEG_RADIUS * 2, PEG_LENGTH)
peg = s3d.at(peg, ry=90, z=SIDE_LENGTH / 2)
pegs = s3d.at(peg, on=s3d.ring(4, SIDE_LENGTH / 2))
s3d.join(body, pegs)