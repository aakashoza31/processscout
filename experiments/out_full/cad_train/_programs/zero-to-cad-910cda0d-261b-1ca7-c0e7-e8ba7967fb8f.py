import sand3d as s3d

WIDTH = 70
LENGTH = 92
THICKNESS = 8
CROSSBAR_WIDTH = WIDTH
CROSSBAR_LENGTH = 12
STEM_WIDTH = 12
STEM_LENGTH = 80
RAIL_WIDTH = 4
RAIL_LENGTH = 48
RAIL_HEIGHT = 4
NOTCH_WIDTH = 2

base = s3d.extrude("base", s3d.rect(CROSSBAR_WIDTH, CROSSBAR_LENGTH), THICKNESS)
stem = s3d.at(s3d.extrude("stem", s3d.rect(STEM_WIDTH, STEM_LENGTH), THICKNESS), y=-CROSSBAR_LENGTH/2-STEM_LENGTH/2)
s3d.join(base, stem)
rail = s3d.at(s3d.extrude("rail", s3d.rect(RAIL_WIDTH, RAIL_LENGTH), RAIL_HEIGHT), y=-42, z=THICKNESS)
s3d.join(base, rail)
notch = s3d.at(s3d.box("notch", STEM_WIDTH+1, NOTCH_WIDTH, THICKNESS+1), y=-19, z=-0.5)
s3d.cut(base, notch)